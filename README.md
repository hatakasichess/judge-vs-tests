# judge-vs-tests

The same set of code solutions is graded twice: by deterministic tests and by a language model with a rubric. The project
measures where they disagree and explains the reasons.

**Status:** In progress. There are no results yet. No judge model has been run. The pipeline works from start to end with an
offline fake judge that answers at random.

The full method, with metrics, sample size and what the study cannot show, is in [PLAN.md](PLAN.md). It was written
before any judge model was run.

## What is here

| | |
|---|---|
| `problems/` | 3 problems so far. Each has a statement, deterministic tests, five solutions and their labels |
| `rubrics/` | Three rubrics: minimal, code review style, and "reject only with a counterexample" |
| `jvt/` | Label check, judge interface, metrics, tables |
| `tests/` | Unit tests for the metrics and the pipeline |

Every problem has five solutions: correct, correct but ugly, plainly wrong, subtly wrong, and wrong with careful comments.
For each wrong one, `labels.json` names the defect and exactly which tests must fail. The label counts only if exactly those
tests fail.

Real judges are listed in `judges.json`. Asking them costs money: copy `.env.example` to `.env`, add the key of the
judge you want (one is enough), and

```
pip install -r requirements.txt
python -m jvt judge gemini-3.5-flash-lite --max-usd 2
```

Every answer is stored as soon as it arrives, so a stopped run continues where it ended. The limit counts thinking
tokens and the calls that are still running, at the list prices in `judges.json`.

`labels.json` contains the answers. Do not show it to a model that you want to test.

## Running it

Python 3.13. Only asking real judges needs other packages.

```
python -m unittest      # unit tests
python -m jvt check     # run every solution against the tests and compare with the labels
python -m jvt demo      # the whole pipeline with the FAKE judge; the numbers are random
python -m jvt report    # rebuild every table from the stored answers of real judges (none yet)
```

`demo` writes to `fake-output/`, which is not in the repository. Set `JVT_TEMP` to put that folder somewhere else. Everything in it is marked as fake, and `report` refuses fake
answers.

## How it was built

So far, by a coding agent (Claude Code with Claude Opus 5.6): the plan, the problems, the solutions, the tests, the rubrics
and the code. The author set the question and the rules of the study. The author's review of the problems and labels, and the
reading and classification of the disagreements, are still to come and will be described here.

Claude wrote the solutions, so a Claude model as judge would be grading code from its own family. See the limits in the plan.

## License

MIT, see [LICENSE](LICENSE).
