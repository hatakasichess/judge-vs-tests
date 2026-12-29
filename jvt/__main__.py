"""Commands: check, demo, judge, report."""
import argparse
import datetime
import re
import shutil
import sys
from pathlib import Path

from . import analyze
from .estimate import estimate
from .judge import RUNS, FakeJudge, collect, load_rubrics, read_answers, run_folder
from .problems import ROOT, check_labels, load_problems, load_sets
from .reasons import load_disputed, load_reasons


# A judge with fewer answers than this for some solution and rubric is unfinished, see PLAN.md.
MIN_ANSWERS = 3


def checked_problems(set_name: str | None = None):
    problems, sets = load_problems(), load_sets()
    if sorted(p.name for p in problems) != sorted(name for names in sets.values() for name in names):
        sys.exit("Every problem must be in exactly one set of sets.json")
    if set_name is not None:
        problems = [p for p in problems if p.name in sets[set_name]]
    mismatches = check_labels(problems)
    if mismatches:
        sys.exit("The labels do not match the tests:\n" + "\n".join(mismatches))
    count = sum(len(p.solutions) for p in problems)
    print(f"Labels match the tests: {len(problems)} problems, {count} solutions.")
    return problems


def demo(repeats: int) -> None:
    problems, rubrics, judge = checked_problems(), load_rubrics(), FakeJudge()
    folder = run_folder(judge.name, judge.is_fake)
    if folder.exists():
        shutil.rmtree(folder)
    new = collect(judge, problems, rubrics, repeats, folder)
    print(f"FAKE judge: {new} random answers stored in {folder}")
    files = analyze.build_report(read_answers(folder), problems, rubrics, fake=True)
    analyze.write_report(files, folder)
    print(files["tables.md"])


def ask_real_judge(arguments) -> None:
    from .providers import load_judge

    problems, rubrics, judge = checked_problems(arguments.set), load_rubrics(), load_judge(arguments.name, arguments.key)
    folder = run_folder(judge.name, judge.is_fake)
    try:
        new = collect(judge, problems, rubrics, arguments.repeats, folder, max_calls=arguments.max_calls,
                      max_usd=arguments.max_usd, max_usd_key=arguments.max_usd_key, workers=arguments.workers, per_minute=arguments.per_minute, last_day=arguments.last_day)
        print(f"{judge.name}: {new} new answers")
    finally:
        records = read_answers(folder)
        output = [record["usage"].get("output_tokens", 0) for record in records]
        wanted = [record for record in records if record["problem"] in {p.name for p in problems}]
        expected = arguments.repeats * len(rubrics) * sum(len(p.solutions) for p in problems)
        print(f"{judge.name}: {len(wanted)} of {expected} answers stored for this set, "
              f"about ${sum(judge.cost(record) for record in records):.4f} for all sets, "
              f"{sum(output) / max(1, len(output)):.0f} output tokens per answer")


def estimate_cost(arguments) -> None:
    from .providers import judge_settings, price_on

    problems = [p for p in load_problems() if p.name in load_sets()[arguments.set]]
    records = read_answers(run_folder(arguments.name, False))
    price = price_on(arguments.name, judge_settings(arguments.name), arguments.day)
    calls, dollars = estimate(records, problems, load_rubrics(), arguments.repeats, price)
    print(f"{arguments.name}, set {arguments.set}: {calls} calls, about ${dollars:.2f} at the list price of {arguments.day}")


def report() -> None:
    folders = sorted(p for p in RUNS.iterdir() if p.is_dir()) if RUNS.exists() else []
    records = [record for folder in folders for record in read_answers(folder)]
    if not records:
        sys.exit("There are no real answers in runs/ yet. To see the pipeline with a fake judge: python -m jvt demo")
    problems, rubrics, reasons = checked_problems(), load_rubrics(), load_reasons()
    answered = {record["problem"] for record in records}
    sets = load_sets()
    for set_name in [name for name, names in sets.items() if not answered & set(names)]:
        print(f"{set_name}: no answers yet")
        del sets[set_name]
    if len(sets) > 1:
        sets["all"] = [name for names in sets.values() for name in names]
    for set_name, names in sets.items():
        in_set = [record for record in records if record["problem"] in names]
        chosen = [problem for problem in problems if problem.name in names]
        files = analyze.build_report(in_set, chosen, rubrics, fake=False, reasons=reasons, min_answers=MIN_ANSWERS,
                                     disputed=load_disputed())
        if not files:
            print(f"{set_name}: no judge is finished yet")
            continue
        analyze.write_report(files, ROOT / "results" / set_name)
        fill_readme(set_name, files["tables.md"])
        print(f"{set_name}: tables from {len(in_set)} stored answers written to results/{set_name}/")


def fill_readme(set_name: str, tables: str, readme: Path = ROOT / "README.md") -> None:
    """Copy sections of tables.md to the README, between <!-- set: heading --> and <!-- end -->."""
    def section(match: re.Match) -> str:
        body = tables.split(f"## {match[1]}\n", 1)[1].split("\n## ", 1)[0].strip()
        return f"<!-- {set_name}: {match[1]} -->\n{body}\n<!-- end -->"

    text = readme.read_text("utf-8")
    text = re.sub(rf"<!-- {set_name}: (.+?) -->.*?<!-- end -->", section, text, flags=re.DOTALL)
    readme.write_text(text, encoding="utf-8", newline="\n")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="python -m jvt")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="run the tests and compare them with the labels")
    demo_parser = commands.add_parser("demo", help="run everything with the offline FAKE judge")
    demo_parser.add_argument("--repeats", type=int, default=5)
    judge_parser = commands.add_parser("judge", help="ask a real judge from judges.json; this costs money")
    judge_parser.add_argument("name")
    judge_parser.add_argument("--set", required=True, choices=list(load_sets()), help="which problems, see sets.json")
    judge_parser.add_argument("--max-usd", type=float, required=True, help="never spend more than this on the judge in total, earlier runs and sets included")
    judge_parser.add_argument("--max-usd-key", type=float, help="the same limit, but only for answers that are stored with the name of the key now in use")
    judge_parser.add_argument("--max-calls", type=int, help="stop after this many new answers")
    judge_parser.add_argument("--repeats", type=int, default=5)
    judge_parser.add_argument("--workers", type=int, default=4, help="calls at the same time")
    judge_parser.add_argument("--last-day", help="start no call after this day (UTC), such as 2026-12-31")
    judge_parser.add_argument("--key", help="take the API key from this variable in .env, such as GEMINI_FREE_API_KEY")
    judge_parser.add_argument("--per-minute", type=float, help="start at most this many calls a minute")
    estimate_parser = commands.add_parser("estimate", help="what asking a judge about a set would cost; asks nobody")
    estimate_parser.add_argument("name")
    estimate_parser.add_argument("--set", required=True, choices=list(load_sets()))
    estimate_parser.add_argument("--repeats", type=int, default=5)
    estimate_parser.add_argument("--day", default=datetime.datetime.now(datetime.timezone.utc).date().isoformat(),
                                 help="use the prices of this day, such as 2027-01-01")
    commands.add_parser("report", help="rebuild every table from the stored answers of real judges")
    arguments = parser.parse_args()
    if arguments.command == "check":
        checked_problems()
    elif arguments.command == "demo":
        demo(arguments.repeats)
    elif arguments.command == "judge":
        ask_real_judge(arguments)
    elif arguments.command == "estimate":
        estimate_cost(arguments)
    else:
        report()


if __name__ == "__main__":
    main()
