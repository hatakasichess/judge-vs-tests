"""Commands: check, demo, report."""
import argparse
import shutil
import sys

from . import analyze
from .judge import RUNS, FakeJudge, collect, load_rubrics, read_answers, run_folder
from .problems import ROOT, check_labels, load_problems


def checked_problems():
    problems = load_problems()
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
    print(f"FAKE judge: {new} random answers stored in {folder.relative_to(ROOT)}")
    files = analyze.build_report(read_answers(folder), problems, rubrics, fake=True)
    analyze.write_report(files, folder)
    print(files["tables.md"])


def report() -> None:
    folders = sorted(p for p in RUNS.iterdir() if p.is_dir()) if RUNS.exists() else []
    records = [record for folder in folders for record in read_answers(folder)]
    if not records:
        sys.exit("There are no real answers in runs/ yet. To see the pipeline with a fake judge: python -m jvt demo")
    problems = checked_problems()
    files = analyze.build_report(records, problems, load_rubrics(), fake=False)
    analyze.write_report(files, ROOT / "results")
    print(f"Tables from {len(records)} stored answers written to results/")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="python -m jvt")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="run the tests and compare them with the labels")
    demo_parser = commands.add_parser("demo", help="run everything with the offline FAKE judge")
    demo_parser.add_argument("--repeats", type=int, default=5)
    commands.add_parser("report", help="rebuild every table from the stored answers of real judges")
    arguments = parser.parse_args()
    if arguments.command == "check":
        checked_problems()
    elif arguments.command == "demo":
        demo(arguments.repeats)
    else:
        report()


if __name__ == "__main__":
    main()
