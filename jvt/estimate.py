"""What a run would cost, from the answers that are already stored. Asks nobody and needs no key."""
from __future__ import annotations

from .judge import build_prompt
from .problems import Problem


def estimate(records: list[dict], problems: list[Problem], rubrics: dict[str, str], repeats: int, price: dict) -> tuple[int, float]:
    """(calls still missing for these problems, US dollars for them)

    Assumes, for every rubric, as many output tokens per answer as in the stored answers. Harder problems may
    need more thinking, so the real cost can be higher.
    """
    stored = {(r["problem"], r["solution"], r["rubric"], r["repeat"]) for r in records}
    calls, dollars = 0, 0.0
    for rubric, text in rubrics.items():
        known = [r["usage"]["output_tokens"] for r in records if r["rubric"] == rubric]
        if not known:
            raise ValueError(f"no stored answers for {rubric}, so there is nothing to estimate from")
        output = sum(known) / len(known)
        for problem in problems:
            for solution in problem.solutions:
                missing = sum((problem.name, solution.name, rubric, n) not in stored for n in range(1, repeats + 1))
                # About 4 characters are one token. The input is the small part of the cost.
                tokens = len(build_prompt(text, problem.spec, solution.code)) / 4
                calls += missing
                dollars += missing * (tokens * price["input"] + output * price["output"]) / 1_000_000
    return calls, dollars
