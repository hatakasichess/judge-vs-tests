"""Loads problems, solutions and labels, and checks the labels against the tests."""
from __future__ import annotations

import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / "problems"
KINDS = {"correct": True, "documented": True, "ugly": True, "plain": False, "subtle": False, "commented": False}
TIMEOUT_SECONDS = 60
WORKERS = 3  # Test processes at the same time. Results do not depend on it.


@dataclass(frozen=True)
class Solution:
    problem: str
    name: str
    code: str
    kind: str
    defect: str
    expected_failures: tuple[str, ...]

    @property
    def key(self) -> str:
        return f"{self.problem}/{self.name}"

    @property
    def is_correct(self) -> bool:
        return KINDS[self.kind]


@dataclass(frozen=True)
class Problem:
    name: str
    spec: str
    solutions: tuple[Solution, ...]


def load_problems(folder: Path = PROBLEMS) -> list[Problem]:
    problems = []
    for path in sorted(p for p in folder.iterdir() if p.is_dir()):
        labels = json.loads((path / "labels.json").read_text("utf-8"))
        files = sorted((path / "solutions").glob("*.py"))
        if [f.stem for f in files] != sorted(labels):
            raise ValueError(f"{path.name}: labels.json and solutions/ do not match")
        solutions = []
        for file in files:
            label = labels[file.stem]
            failures = tuple(sorted(label.get("fails", ())))
            if KINDS[label["kind"]] == bool(failures):
                raise ValueError(f"{path.name}/{file.stem}: only a wrong solution names failing tests")
            solutions.append(
                Solution(path.name, file.stem, file.read_text("utf-8"), label["kind"], label.get("defect", ""), failures)
            )
        problems.append(Problem(path.name, (path / "spec.md").read_text("utf-8"), tuple(solutions)))
    return problems


def load_sets(path: Path = ROOT / "sets.json") -> dict[str, list[str]]:
    """Set name -> problem names. Sets are analysed apart, because the rubrics were tried out on the pilot."""
    return json.loads(path.read_text("utf-8"))


def run_tests(solution: Solution) -> dict[str, str]:
    """Test name -> "" if passed, otherwise the error. Runs in a separate process."""
    folder = PROBLEMS / solution.problem
    done = subprocess.run(
        [sys.executable, "-I", str(ROOT / "jvt" / "run_one.py"), str(folder / "tests.py"),
         str(folder / "solutions" / f"{solution.name}.py")],
        capture_output=True, text=True, encoding="utf-8", timeout=TIMEOUT_SECONDS,
    )
    if done.returncode != 0:
        raise RuntimeError(f"{solution.key}: the test runner failed\n{done.stderr}")
    return json.loads(done.stdout)


def check_labels(problems: list[Problem]) -> list[str]:
    """Compares every label with the tests. Returns the mismatches."""
    solutions = [solution for problem in problems for solution in problem.solutions]
    with ThreadPoolExecutor(WORKERS) as pool:
        all_results = list(pool.map(run_tests, solutions))
    mismatches = []
    for solution, results in zip(solutions, all_results):
        failed = tuple(sorted(name for name, error in results.items() if error))
        if failed != solution.expected_failures:
            mismatches.append(
                f"{solution.key} ({solution.kind}): expected to fail {list(solution.expected_failures)}, "
                f"failed {list(failed)}"
            )
    return mismatches
