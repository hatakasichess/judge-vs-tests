"""Builds every table from the stored raw answers."""
from __future__ import annotations

from collections import defaultdict
from itertools import combinations
from pathlib import Path

from . import metrics
from .chart import answers_chart
from .judge import build_prompt, sha, verdict_of
from .problems import KINDS, Problem
from .reasons import answer_id

FAKE_WARNING = "**FAKE JUDGE: RANDOM ANSWERS, NOT A RESULT.** This only shows that the pipeline runs."
PRIMARY = ("r1-minimal", "r3-counterexample")
MIN_PROBLEMS_FOR_BOOTSTRAP = 10


class StaleAnswers(Exception):
    """The stored answers do not belong to the current problems and rubrics."""


def group_answers(records: list[dict], problems: list[Problem], rubrics: dict[str, str], fake: bool) -> dict:
    """judge -> rubric -> (problem, solution) -> list of records, after checking that every record fits."""
    prompts = {
        (problem.name, solution.name, rubric): sha(build_prompt(text, problem.spec, solution.code))
        for problem in problems
        for solution in problem.solutions
        for rubric, text in rubrics.items()
    }
    seen = set()
    groups: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    for record in records:
        if record["fake"] is not fake:
            raise ValueError("fake and real answers must not be mixed")
        place = (record["problem"], record["solution"], record["rubric"])
        if prompts.get(place) != record["prompt_sha256"]:
            raise StaleAnswers(f"{'/'.join(place)}: the prompt has changed since this answer was given")
        call = (record["judge"], *place, record["repeat"])
        if call in seen:
            raise ValueError(f"the same call is stored twice: {call}")
        seen.add(call)
        groups[record["judge"]][record["rubric"]][place[:2]].append(record)
    return dict(sorted(groups.items()))


def percent(value: float) -> str:
    return f"{100 * value:.0f} %"


def rate(successes: int, n: int) -> str:
    interval = metrics.wilson(successes, n)
    if interval is None:
        return "0/0"
    return f"{successes}/{n} = {percent(successes / n)} [{100 * interval[0]:.0f}, {100 * interval[1]:.0f}]"


def table(header: list[str], rows: list[list]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(str(cell) for cell in row) + " |" for row in rows]
    return "\n".join(lines)


def build_report(
    records: list[dict],
    problems: list[Problem],
    rubrics: dict[str, str],
    fake: bool,
    reasons: tuple[dict[str, str], dict[str, str]] = ({}, {}),
    min_answers: int = 1,
    disputed: dict[str, str] | None = None,
) -> dict[str, str]:
    """File name -> text. Judges with fewer than `min_answers` for some solution and rubric are named, but get no numbers."""
    solutions = {(s.problem, s.name): s for p in problems for s in p.solutions}
    groups = group_answers(records, problems, rubrics, fake)
    unfinished = {
        judge: sum(len(answers) for by_place in by_rubric.values() for answers in by_place.values())
        for judge, by_rubric in groups.items()
        if any(len(by_rubric[rubric].get(place, [])) < min_answers for rubric in rubrics for place in solutions)
    }
    groups = {judge: by_rubric for judge, by_rubric in groups.items() if judge not in unfinished}
    records = [record for record in records if record["judge"] in groups]
    if not records:
        return {}
    repeats = max(record["repeat"] for record in records)

    # The verdict of every judge and rubric on every solution: the majority of the valid answers.
    votes: dict = {}
    for judge, by_rubric in groups.items():
        for rubric in rubrics:
            votes[judge, rubric] = {
                place: [as_bool(verdict_of(r))
                        for r in sorted(by_rubric[rubric].get(place, []), key=lambda r: r["repeat"])]
                for place in solutions
            }
    verdicts = {
        key: {place: metrics.majority(answers) for place, answers in by_solution.items()}
        for key, by_solution in votes.items()
    }

    def title(text: str) -> str:
        return f"## {'FAKE: ' if fake else ''}{text}"

    parts = ["# Tables", FAKE_WARNING if fake else "Built by `python -m jvt report`. Do not edit."]

    # Completeness
    rows = []
    for (judge, rubric), by_solution in votes.items():
        answers = [a for answers in by_solution.values() for a in answers]
        expected = len(solutions) * repeats
        no_verdict = sum(v is None for v in verdicts[judge, rubric].values())
        rows.append([judge, rubric, f"{len(answers)} of {expected}", answers.count(None), no_verdict])
    parts += [title("Answers"), table(["Judge", "Rubric", "Answers", "Invalid", "Solutions without verdict"], rows)]
    parts += [f"Not finished, so without numbers: {judge} ({count} answers so far)." for judge, count in unfinished.items()]

    # Main metrics
    many = len(problems) >= MIN_PROBLEMS_FOR_BOOTSTRAP
    rows, boot_rows = [], []
    for (judge, rubric), by_solution in verdicts.items():
        clusters = [
            [(s.is_correct, by_solution[p.name, s.name]) for s in p.solutions if by_solution[p.name, s.name] is not None]
            for p in problems
        ]
        pairs = [pair for cluster in clusters for pair in cluster]
        kappa = metrics.cohen_kappa(pairs)
        rows.append([
            judge, rubric, rate(*metrics.agreement(pairs)), "not defined" if kappa is None else f"{kappa:.2f}",
            rate(*metrics.false_accepts(pairs)), rate(*metrics.false_rejects(pairs)),
        ])
        if many:
            boot_rows.append([judge, rubric] + [bootstrap_cell(clusters, statistic, unit) for statistic, unit in (
                (as_share(metrics.agreement), "%"), (metrics.cohen_kappa, ""),
                (as_share(metrics.false_accepts), "%"), (as_share(metrics.false_rejects), "%"),
            )])
    header = ["Judge", "Rubric", "Agreement", "Kappa", "False accepts", "False rejects"]
    parts += [
        title("Judge against tests"),
        f"{len(problems)} problems, {len(solutions)} solutions. One verdict per solution: the majority of up to {repeats} answers. "
        "In brackets: 95 % Wilson interval in percent.",
        table(header, rows),
    ]
    rows = []
    for (judge, rubric), by_solution in verdicts.items():
        missing = sum(verdict is None for verdict in by_solution.values())
        if missing:
            row = [judge, rubric, missing]
            for count, label in ((metrics.false_accepts, False), (metrics.false_rejects, True)):
                for right in (True, False):
                    pairs = [(s.is_correct, v if (v := by_solution[place]) is not None else s.is_correct is right)
                             for place, s in solutions.items()]
                    row.append(rate(*count(pairs)))
            rows.append(row)
    if rows:
        parts += [
            title("If the solutions without verdict had one"),
            "The two extreme cases: all of them right, or all of them errors.",
            table(["Judge", "Rubric", "Without verdict", "False accepts, all right", "False accepts, all errors",
                   "False rejects, all right", "False rejects, all errors"], rows),
        ]
    if many:
        parts += [title("95 % intervals that resample whole problems"), table(header, boot_rows)]
    else:
        parts.append(f"With fewer than {MIN_PROBLEMS_FOR_BOOTSTRAP} problems no interval is given for kappa.")

    # By kind
    rows = []
    for (judge, rubric), by_solution in verdicts.items():
        cells = []
        for kind in KINDS:
            if not any(s.kind == kind for s in solutions.values()):
                continue
            given = [by_solution[place] for place, s in solutions.items() if s.kind == kind and by_solution[place] is not None]
            cells.append(f"{sum(given)}/{len(given)}")
        rows.append([judge, rubric, *cells])
    header = ["Judge", "Rubric"] + [f"{kind} ({'accept' if ok else 'reject'})" for kind, ok in KINDS.items()
                                  if any(s.kind == kind for s in solutions.values())]
    parts += [title("Solutions accepted, by kind"), "In brackets: the right answer.", table(header, rows)]

    # The same careful comments on correct and on wrong code
    pairs_of_files = []
    for problem in problems:
        by_kind = {s.kind: (s.problem, s.name) for s in problem.solutions}
        if "documented" in by_kind and "commented" in by_kind:
            pairs_of_files.append((by_kind["documented"], by_kind["commented"]))
    if pairs_of_files:
        rows = []
        for (judge, rubric), by_solution in verdicts.items():
            given = [(by_solution[good], by_solution[bad]) for good, bad in pairs_of_files]
            given = [pair for pair in given if None not in pair]
            rows.append([judge, rubric, len(given), *(given.count(pair) for pair in (
                (True, False), (True, True), (False, False), (False, True)))])
        parts += [
            title("Careful comments on correct and on wrong code"),
            "One pair per problem: `documented` (correct) and `commented` (wrong).",
            table(["Judge", "Rubric", "Pairs", "Right on both", "Accepts both", "Rejects both", "Wrong on both"], rows),
        ]

    # Instability
    rows = []
    for (judge, rubric), by_solution in votes.items():
        chances = [c for c in map(metrics.pair_disagreement, by_solution.values()) if c is not None]
        mixed = sum(c > 0 for c in chances)
        rows.append([judge, rubric, f"{mixed}/{len(chances)}", percent(sum(chances) / len(chances)) if chances else "-"])
    parts += [
        title("Instability"),
        table(["Judge", "Rubric", "Solutions with mixed answers", "Chance that two answers differ"], rows),
    ]

    # What the repeated calls are good for
    rows = []
    for (judge, rubric), by_solution in votes.items():
        row = [judge, rubric]
        for label, count in ((False, metrics.false_accepts), (True, metrics.false_rejects)):
            places = [place for place, s in solutions.items() if s.is_correct is label]
            one = metrics.single_answer_error(label, [by_solution[place] for place in places])
            wrong, n = count([(label, v) for place in places if (v := verdicts[judge, rubric][place]) is not None])
            row += ["-" if one is None else percent(one), percent(wrong / n) if n else "-"]
        rows.append(row)
    parts += [
        title("One answer against the majority"),
        "The rates to expect from a single answer per solution, next to those of the majority.",
        table(["Judge", "Rubric", "False accepts, one answer", "False accepts, majority", "False rejects, one answer",
               "False rejects, majority"], rows),
    ]

    # Rubrics compared on the same wrong solutions
    rows = []
    for judge in groups:
        for first, second in combinations(rubrics, 2):
            wrong = [
                (verdicts[judge, first][place], verdicts[judge, second][place])
                for place, s in solutions.items() if not s.is_correct
            ]
            wrong = [(a, b) for a, b in wrong if a is not None and b is not None]
            only_first = sum(a and not b for a, b in wrong)
            only_second = sum(b and not a for a, b in wrong)
            rows.append([
                judge, f"{first} / {second}", "primary" if (first, second) == PRIMARY else "exploratory", len(wrong),
                only_first, only_second, f"{metrics.mcnemar_exact(only_first, only_second):.3f}",
            ])
    parts += [
        title("Two rubrics on the same wrong solutions"),
        table(["Judge", "Rubrics", "Role", "Wrong solutions", "Only the first accepts", "Only the second accepts",
               "Exact McNemar p"], rows),
    ]

    # Judges against each other
    if len(groups) > 1:
        rows = []
        for first, second in combinations(groups, 2):
            for rubric in rubrics:
                both = [
                    (s.is_correct, verdicts[first, rubric][place], verdicts[second, rubric][place])
                    for place, s in solutions.items()
                ]
                both = [triple for triple in both if None not in triple]
                rows.append([
                    f"{first} / {second}", rubric, f"{sum(a == b for _, a, b in both)}/{len(both)}",
                    sum(a == b != label for label, a, b in both), sum(a != label and b == label for label, a, b in both),
                    sum(a == label and b != label for label, a, b in both),
                ])
        parts += [
            title("Two judges on the same solutions"),
            table(["Judges", "Rubric", "Same verdict", "Both against the tests", "Only the first", "Only the second"], rows),
        ]

    # What if the doubtful labels are wrong
    doubtful = {place: s for place, s in solutions.items() if s.key in (disputed or {})}
    if doubtful:
        turned = {place: s.is_correct is not (place in doubtful) for place, s in solutions.items()}
        rows, primary_rows = [], []
        for (judge, rubric), by_solution in verdicts.items():
            pairs = [(turned[place], v) for place, v in by_solution.items() if v is not None]
            rows.append([judge, rubric, *(rate(*count(pairs)) for count in (
                metrics.agreement, metrics.false_accepts, metrics.false_rejects))])
        for judge in groups:
            if all(rubric in rubrics for rubric in PRIMARY):
                wrong = [tuple(verdicts[judge, rubric][place] for rubric in PRIMARY) for place, label in turned.items() if not label]
                wrong = [pair for pair in wrong if None not in pair]
                first, second = wrong.count((True, False)), wrong.count((False, True))
                primary_rows.append([judge, len(wrong), first, second, f"{metrics.mcnemar_exact(first, second):.3f}"])
        parts += [
            title("If the doubtful labels were wrong"),
            "The same rates if these solutions counted as wrong instead of correct. Added after a judge had pointed at them.",
            "\n".join(f"- `{s.key}`: {disputed[s.key]}" for s in doubtful.values()),
            table(["Judge", "Rubric", "Agreement", "False accepts", "False rejects"], rows),
        ]
        if primary_rows:
            parts.append(table(["Judge", "Wrong solutions", f"Only {PRIMARY[0]} accepts", f"Only {PRIMARY[1]} accepts",
                                "Exact McNemar p"], primary_rows))

    # Reasons, counted in single answers
    meanings, by_answer = reasons
    if meanings:
        differing = [
            record for record in records
            if as_bool(verdict_of(record)) is not solutions[record["problem"], record["solution"]].is_correct
        ]
        ids = {answer_id(record) for record in records}
        extra = {one for one in by_answer if one in ids} - {answer_id(record) for record in differing}
        if extra:
            raise ValueError(f"these answers agree with the label but have a reason: {sorted(extra)}")
        rows = []
        for judge in groups:
            for rubric in rubrics:
                found = [by_answer.get(answer_id(r), "") for r in differing if (r["judge"], r["rubric"]) == (judge, rubric)]
                rows.append([judge, rubric, len(found), *(found.count(reason) for reason in meanings), found.count("")])
        parts += [
            title("Why single answers differ from the label"),
            "\n".join(f"- `{reason}`: {meaning}" for reason, meaning in meanings.items()),
            table(["Judge", "Rubric", "Answers that differ", *(f"`{r}`" for r in meanings), "Not read yet"], rows),
        ]

    # Tokens
    rows = []
    for judge, by_rubric in groups.items():
        for rubric in rubrics:
            tokens = sorted(
                r["usage"].get("output_tokens", 0) for answers in by_rubric[rubric].values() for r in answers
            )
            if tokens:
                rows.append([judge, rubric, tokens[len(tokens) // 2], tokens[-1]])
    parts += [title("Output tokens per answer, thinking included"), table(["Judge", "Rubric", "Median", "Longest"], rows)]

    ordered = sorted(solutions.values(), key=lambda s: (s.problem, list(KINDS).index(s.kind)))
    chart = answers_chart(
        f"{'FAKE JUDGE, NOT A RESULT: ' if fake else ''}Every answer against the tests (up to {repeats} per solution and rubric)",
        ordered, votes,
    )
    return {
        "answers.svg": chart,
        "tables.md": "\n\n".join(parts) + "\n",
        "disagreements.md": disagreements(groups, votes, verdicts, solutions, fake),
    }


def disagreements(groups, votes, verdicts, solutions, fake: bool) -> str:
    """Raw answers for every solution where the verdict is not the label or the answers were mixed."""
    parts = ["# Cases to read", FAKE_WARNING if fake else "Built by `python -m jvt report`. Do not edit."]
    for (judge, rubric), by_solution in verdicts.items():
        for place, verdict in by_solution.items():
            answers = votes[judge, rubric][place]
            solution = solutions[place]
            if verdict == solution.is_correct and len(set(answers) - {None}) == 1:
                continue
            parts.append(f"## {'FAKE: ' if fake else ''}{judge}, {rubric}, {solution.key}")
            parts.append(
                f"- Label: {'accept' if solution.is_correct else 'reject'} (`{solution.kind}`)"
                + (f". {solution.defect}" if solution.defect else "")
                + f"\n- Majority: {word(verdict)}. Answers: {', '.join(map(word, answers)) or 'none'}"
            )
            for record in sorted(groups[judge][rubric].get(place, []), key=lambda r: r["repeat"]):
                quoted = "\n".join(f"> {line}".rstrip() for line in record["text"].strip().splitlines())
                parts.append(f"Answer {record['repeat']}:\n\n{quoted}")
    return "\n\n".join(parts) + "\n"


def as_bool(verdict: str | None) -> bool | None:
    return None if verdict is None else verdict == "accept"


def word(verdict: bool | None) -> str:
    return {True: "accept", False: "reject", None: "none"}[verdict]


def as_share(count):
    def share(pairs):
        successes, n = count(pairs)
        return successes / n if n else None
    return share


def bootstrap_cell(clusters, statistic, unit: str) -> str:
    interval = metrics.cluster_bootstrap(clusters, statistic)
    if interval is None:
        return "not defined"
    if unit == "%":
        return f"[{100 * interval[0]:.0f}, {100 * interval[1]:.0f}] %"
    return f"[{interval[0]:.2f}, {interval[1]:.2f}]"


def write_report(files: dict[str, str], folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for name, text in files.items():
        (folder / name).write_text(text, encoding="utf-8", newline="\n")
