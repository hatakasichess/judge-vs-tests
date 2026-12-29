"""Prompts, the judge interface, the offline fake judge, and storage of raw answers."""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import random
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from dataclasses import dataclass, field
from pathlib import Path
from typing import Protocol

from .problems import ROOT, Problem, Solution

RUBRICS = ROOT / "rubrics"
RUNS = ROOT / "runs"
# Temporary files only. JVT_TEMP moves them, for example to another drive.
FAKE_OUTPUT = Path(os.environ.get("JVT_TEMP") or ROOT) / "fake-output"
ANSWER_FORMAT = "answer-format"


def load_rubrics(folder: Path = RUBRICS) -> dict[str, str]:
    """Rubric name -> full instructions, with the shared answer format at the end."""
    answer_format = (folder / f"{ANSWER_FORMAT}.md").read_text("utf-8").strip()
    return {
        path.stem: f"{path.read_text('utf-8').strip()}\n\n{answer_format}"
        for path in sorted(folder.glob("r*.md"))
    }


def build_prompt(rubric: str, spec: str, code: str) -> str:
    """All that a judge sees. Takes plain text, so labels and names cannot get in."""
    return (
        f"{rubric}\n\n<statement>\n{spec.strip()}\n</statement>\n\n"
        f"<solution>\n{code.strip()}\n</solution>\n"
    )


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Reply:
    text: str
    model: str  # The model name that the provider reports.
    usage: dict = field(default_factory=dict)
    raw: dict = field(default_factory=dict)  # The provider's full response.


class Judge(Protocol):
    name: str
    is_fake: bool

    def ask(self, prompt: str, call: str) -> Reply:
        """One separate conversation. `call` identifies the call; a real judge must not send it to the model."""


class FakeJudge:
    """Offline stand-in that flips a coin and never looks at the code.

    It exists to test the pipeline. About one answer in ten is malformed, as real ones sometimes are.
    """

    name = "fake"
    is_fake = True

    def ask(self, prompt: str, call: str) -> Reply:
        coin = random.Random(sha(prompt + call))
        if coin.random() < 0.1:
            text = "FAKE ANSWER, malformed on purpose."
        else:
            verdict = coin.choice(["accept", "reject"])
            text = "FAKE ANSWER from a coin flip.\n" + json.dumps(
                {"verdict": verdict, "reason": "FAKE: random, the code was not read."}
            )
        return Reply(text, "fake-coin-flip")


def parse_verdict(text: str) -> str | None:
    """"accept", "reject" or None. Only the last line counts, and it must be the JSON object asked for."""
    lines = [line.strip() for line in text.strip().splitlines()]
    lines = [line for line in lines if line and not line.startswith("```")]
    if not lines:
        return None
    try:
        answer = json.loads(lines[-1])
    except json.JSONDecodeError:
        return None
    verdict = answer.get("verdict") if isinstance(answer, dict) else None
    return verdict if verdict in ("accept", "reject") else None


def was_cut_off(record: dict) -> bool:
    """The provider says that the answer reached the token limit. Google and OpenAI use `status`, Anthropic `stop_reason`."""
    raw = record.get("raw") or {}
    return raw.get("status") == "incomplete" or raw.get("stop_reason") == "max_tokens"


def verdict_of(record: dict) -> str | None:
    """The verdict of a stored answer. A cut-off answer is invalid even if a verdict can be read from it, see PLAN.md."""
    return None if was_cut_off(record) else parse_verdict(record["text"])


def run_folder(name: str, is_fake: bool) -> Path:
    return (FAKE_OUTPUT if is_fake else RUNS) / name


def read_answers(folder: Path) -> list[dict]:
    path = folder / "raw.jsonl"
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text("utf-8").splitlines() if line.strip()]


def answer_key(record: dict) -> tuple:
    return record["problem"], record["solution"], record["rubric"], record["repeat"]


class RateLimited(Exception):
    """The provider refuses the call for now. It was not answered and can be asked again after `seconds`."""

    def __init__(self, seconds: float, message: str):
        super().__init__(message)
        self.seconds = seconds


# So many refusals in a row, each after the wait that the provider asked for, mean that waiting does not help.
MAX_WAITS = 5


def wait_visibly(seconds: float, reason: str) -> None:
    """Says how long and why. Looks at the clock every minute, so that a computer that slept does not wait longer."""
    end = time.time() + seconds
    until = datetime.datetime.fromtimestamp(end, datetime.timezone.utc)
    print(f"waiting {seconds / 60:.0f} minutes, until {until:%d %B %H:%M} UTC: {reason}", flush=True)
    while (left := end - time.time()) > 0:
        time.sleep(min(left, 60))


def today() -> str:
    return datetime.datetime.now(datetime.timezone.utc).date().isoformat()


def collect(
    judge: Judge,
    problems: list[Problem],
    rubrics: dict[str, str],
    repeats: int,
    folder: Path,
    *,
    max_calls: int | None = None,
    max_usd: float | None = None,
    max_usd_key: float | None = None,
    workers: int = 1,
    per_minute: float | None = None,
    last_day: str | None = None,
) -> int:
    """Asks for missing answers and appends each one to raw.jsonl at once. Returns the number of new answers.

    A stopped run can be started again: stored answers are never asked for twice or overwritten. A call starts
    only if the stored answers, the running calls and this call together stay within `max_usd` even when every one of them
    is as long as it can be. No call starts after `last_day` (UTC), for example because the price goes up then.
    `max_usd_key` is the same limit for the answers that came through the judge's present key, also in earlier runs.
    If the provider's rate limit is reached, it says so, waits and asks the refused calls again.
    """
    folder.mkdir(parents=True, exist_ok=True)
    records = read_answers(folder)
    stored = {answer_key(record) for record in records}
    cost = getattr(judge, "cost", lambda record: 0.0)
    max_cost = getattr(judge, "max_cost", lambda prompt: 0.0)
    spent = sum(cost(record) for record in records)
    key_name = getattr(judge, "key_name", None)
    if max_usd_key is not None and key_name is None:
        raise ValueError("max_usd_key needs a judge with a key")
    spent_key = sum(cost(record) for record in records if key_name is not None and record.get("key") == key_name)
    # One repeat of everything before the next repeat, so that a stopped run is still balanced.
    waiting = [
        (solution, rubric, repeat, build_prompt(instructions, problem.spec, solution.code))
        for repeat in range(1, repeats + 1)
        for problem in problems
        for solution in problem.solutions
        for rubric, instructions in rubrics.items()
        if (problem.name, solution.name, rubric, repeat) not in stored
    ][:max_calls]
    waiting.reverse()

    new, error, running, next_start = 0, None, {}, 0.0
    limited, waits = None, 0
    with (folder / "raw.jsonl").open("a", encoding="utf-8", newline="\n") as file, ThreadPoolExecutor(workers) as pool:
        while True:
            if limited is not None and not running and error is None:
                waits += 1
                if waits > MAX_WAITS:
                    raise limited
                wait_visibly(limited.seconds, str(limited))
                limited = None
            while waiting and error is None and limited is None and len(running) < workers:
                if last_day is not None and today() > last_day:
                    break
                prompt = waiting[-1][-1]
                reserved = sum(max_cost(call[-1]) for call in running.values())
                if max_usd is not None and spent + reserved + max_cost(prompt) > max_usd:
                    break
                if max_usd_key is not None and spent_key + reserved + max_cost(prompt) > max_usd_key:
                    break
                if per_minute is not None:
                    time.sleep(max(0.0, next_start - time.monotonic()))
                    next_start = time.monotonic() + 60 / per_minute
                solution, rubric, repeat, prompt = waiting.pop()
                call = repr((solution.key, rubric, repeat))
                running[pool.submit(judge.ask, prompt, call)] = (solution, rubric, repeat, prompt)
            if not running:
                if limited is not None and error is None:
                    continue
                break
            for future in wait(running, return_when=FIRST_COMPLETED).done:
                solution, rubric, repeat, prompt = running.pop(future)
                if isinstance(future.exception(), RateLimited):
                    waiting.append((solution, rubric, repeat, prompt))
                    limited = max(limited or future.exception(), future.exception(), key=lambda e: e.seconds)
                    continue
                if future.exception() is not None:
                    error = error or future.exception()
                    continue
                record = _record(judge, solution, rubric, repeat, prompt, future.result())
                file.write(json.dumps(record, ensure_ascii=False) + "\n")
                file.flush()
                spent += cost(record)
                spent_key += cost(record)
                new, waits = new + 1, 0
                if new % 50 == 0:
                    print(f"{new} new answers, {len(waiting) + len(running)} to go", flush=True)
    if error is not None:
        raise error
    return new


def _record(judge: Judge, solution: Solution, rubric: str, repeat: int, prompt: str, reply: Reply) -> dict:
    return {
        "fake": judge.is_fake,
        "judge": judge.name,
        "model": reply.model,
        "settings": getattr(judge, "settings", {}),
        # Only the name of the variable in .env, never the key. It tells which access tier an answer came from.
        "key": getattr(judge, "key_name", None),
        "problem": solution.problem,
        "solution": solution.name,
        "rubric": rubric,
        "repeat": repeat,
        "prompt_sha256": sha(prompt),
        "time": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "text": reply.text,
        "usage": reply.usage,
        "raw": reply.raw,
    }
