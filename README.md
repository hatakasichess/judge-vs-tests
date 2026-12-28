# judge-vs-tests

The same set of code solutions is graded twice: by deterministic tests and by a language model with a rubric. The project
measures where they disagree and explains the reasons.

**Status:** the pilot is done: 3 problems, 15 solutions, 2 judges, 450 answers. The main set, 17 harder problems with 102
solutions, is ready, but no judge has been asked about it yet. The pilot is **too small for general conclusions**. It shows what kinds of disagreement exist, not how
often they happen.

The full method, with metrics, sample size and what the study cannot show, is in [PLAN.md](PLAN.md). It was written
before any judge model was run. What changed later is in its [change log](PLAN.md#change-log).

## What the pilot shows

![Grid of all 450 answers. Most agree with the tests. Both judges reject the ugly but correct solutions with rubric R2. Flash-Lite accepts wrong solutions, mostly of the problem free-slots.](results/pilot/answers.svg)

The rubrics: **R1** only asks whether the solution is correct. **R2** is a typical review rubric with scores for correctness, edge
cases, readability and documentation. **R3** allows a rejection only with a concrete counterexample.

<!-- pilot: Judge against tests -->
3 problems, 15 solutions. One verdict per solution: the majority of 5 answers. In brackets: 95 % Wilson interval in percent.

| Judge | Rubric | Agreement | Kappa | False accepts | False rejects |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 13/15 = 87 % [62, 96] | 0.74 | 2/9 = 22 % [6, 55] | 0/6 = 0 % [0, 39] |
| gemini-3.5-flash-lite | r2-quality | 10/15 = 67 % [42, 85] | 0.29 | 2/9 = 22 % [6, 55] | 3/6 = 50 % [19, 81] |
| gemini-3.5-flash-lite | r3-counterexample | 14/15 = 93 % [70, 99] | 0.86 | 1/9 = 11 % [2, 43] | 0/6 = 0 % [0, 39] |
| gemini-3.8-flash | r1-minimal | 15/15 = 100 % [80, 100] | 1.00 | 0/9 = 0 % [0, 30] | 0/6 = 0 % [0, 39] |
| gemini-3.8-flash | r2-quality | 12/15 = 80 % [55, 93] | 0.55 | 0/9 = 0 % [0, 30] | 3/6 = 50 % [19, 81] |
| gemini-3.8-flash | r3-counterexample | 15/15 = 100 % [80, 100] | 1.00 | 0/9 = 0 % [0, 30] | 0/6 = 0 % [0, 39] |

With fewer than 10 problems no interval is given for kappa.
<!-- end -->

1. **The review rubric made both judges reject correct code.** With R2, both rejected all three correct but ugly solutions, in 29 of 30
   answers. With R1 and R3 they never rejected a correct solution. In all 29 answers the judge itself says that
   the code works, and rejects it for one-letter names, missing comments or slowness. So this is not a mistake about the code. R2 asks "would
   you approve this?", and the tests ask "does it work?". Whoever uses such a rubric to measure correctness measures something else.
2. **The stronger judge made no other mistake here.** With R1 and R3, Gemini 3.8 Flash agreed with the tests on all 15 solutions, in all 150
   answers. These problems are too easy to show where it fails.
3. **The cheaper judge accepted broken code, and often vouched for it.** Gemini 3.5 Flash-Lite accepted a wrong solution in 22 of 135
   answers. In 17 of the 22 it says that the very rule that is broken is handled, for example that bookings without length have no
   effect. In the other 5 it does not mention the rule. 20 of the 22 are about two solutions of one problem.
4. **Asking again gives another answer.** With R1, Flash-Lite accepted these same two solutions 3 times out of 5, and found the exact defect
   the other times. A single answer would not show that. The majority does not repair it either: for a solution that is accepted more often than not, it turns
   an error in 60 % of the answers into one in 100 %. For this judge and rubric the false accept rate is 13 % with one answer and 22 % with the majority.

<!-- pilot: One answer against the majority -->
The rates to expect from a single answer per solution, next to those of the majority.

| Judge | Rubric | False accepts, one answer | False accepts, majority | False rejects, one answer | False rejects, majority |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 13 % | 22 % | 0 % | 0 % |
| gemini-3.5-flash-lite | r2-quality | 24 % | 22 % | 47 % | 50 % |
| gemini-3.5-flash-lite | r3-counterexample | 11 % | 11 % | 0 % | 0 % |
| gemini-3.8-flash | r1-minimal | 0 % | 0 % | 0 % | 0 % |
| gemini-3.8-flash | r2-quality | 0 % | 0 % | 50 % | 50 % |
| gemini-3.8-flash | r3-counterexample | 0 % | 0 % | 0 % | 0 % |
<!-- end -->

5. **No difference between R1 and R3 was found** in false accepts, the main comparison of the study: 2 of 9 against 1 of 9 for Flash-Lite, 0 of 9
   against 0 of 9 for 3.8 Flash. With 9 wrong solutions, a difference could hardly have been found.

Why single answers differ from the tests:

<!-- pilot: Why single answers differ from the label -->
- `style`: The judge says that the code works, and rejects it for its readability, missing comments or speed.
- `rule-waved-through`: The judge accepts wrong code and says in words that the broken rule is handled.
- `rule-not-mentioned`: The judge accepts wrong code and does not mention the broken rule.
- `format`: The verdict is there and right, but not in the format that was asked for.

| Judge | Rubric | Answers that differ | `style` | `rule-waved-through` | `rule-not-mentioned` | `format` | Not read yet |
|---|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 6 | 0 | 3 | 3 | 0 | 0 |
| gemini-3.5-flash-lite | r2-quality | 25 | 14 | 9 | 2 | 0 | 0 |
| gemini-3.5-flash-lite | r3-counterexample | 7 | 0 | 5 | 0 | 2 | 0 |
| gemini-3.8-flash | r1-minimal | 0 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.8-flash | r2-quality | 15 | 15 | 0 | 0 | 0 | 0 |
| gemini-3.8-flash | r3-counterexample | 0 | 0 | 0 | 0 | 0 | 0 |
<!-- end -->

All tables are in [results/pilot/tables.md](results/pilot/tables.md), and the raw answers of the cases above in
[results/pilot/disagreements.md](results/pilot/disagreements.md).

### Limits

- **The sample is tiny.** 0 false accepts out of 9 still allows a true rate of up to 30 %. Five solutions share a problem, so even these intervals are
  probably too narrow.
- Both judges are from Google, and neither is its strongest model. Other families were not tested.
- The solutions, the bugs and the labels were made by Claude for this study. Real pull requests are longer and have no full statement, and
  their bugs are not chosen by anyone. The rates describe this set only.
- In the pilot only wrong solutions have careful comments. So it cannot say whether comments mislead a judge. The main set also
  has correct solutions with such comments.
- The reasons were assigned by Claude and not checked by a person.
- Flash-Lite ran on Google's free tier, 3.8 Flash almost entirely on a paid account. Whether that matters was not tested.
- Two answers were cut from the count, because the verdict was wrapped in `<json>` tags instead of standing alone on the last line. Both rejected a wrong
  solution. The rule for reading answers was fixed before the run and was not loosened afterwards.

## What is here

| | |
|---|---|
| `problems/` | 20 problems. Each has a statement, deterministic tests, five or six solutions and their labels |
| `sets.json` | Which problems belong to the pilot and which to the main set |
| `rubrics/` | The three rubrics, frozen after the pilot |
| `runs/` | Every raw answer, with model name, time, token usage and a hash of the prompt |
| `analysis/` | The reason for every answer that differs from the tests |
| `results/` | Tables, chart and cases, built from the three folders above |
| `jvt/` | Label check, judge interface, metrics, tables |
| `tests/` | Unit tests for the metrics and the pipeline |

The solutions of a problem are: correct, correct but ugly, plainly wrong, subtly wrong, and wrong with careful comments. The problems of the main
set also have a correct one with careful comments, which is the same program without the defect. For each wrong one, `labels.json` names the defect and exactly which tests must
fail. The label counts only if exactly those tests fail.

`labels.json` contains the answers. Do not show it to a model that you want to test.

## Running it

Python 3.13. Only asking real judges needs other packages.

```
python -m jvt report    # rebuild every table, the chart and the tables on this page from the stored answers
python -m jvt check     # run every solution against the tests and compare with the labels
python -m jvt demo      # the whole pipeline with a FAKE judge; the numbers are random
python -m unittest      # unit tests
```

`report` stops if a statement, a solution or a rubric has changed since the answers were given. `demo` writes to `fake-output/`, which is not in the
repository. Set `JVT_TEMP` to put that folder somewhere else. Everything in it is marked as fake, and `report` refuses fake answers.

Real judges are listed in `judges.json`. Asking them costs money: copy `.env.example` to `.env`, add the key of the
judge you want (one is enough), and

```
pip install -r requirements.txt
python -m jvt estimate gemini-3.5-flash-lite --set main              # asks nobody, needs no key
python -m jvt judge gemini-3.5-flash-lite --set main --max-usd 8
```

Every answer is stored as soon as it arrives, so a stopped run continues where it ended. The limit counts thinking
tokens, the calls that are still running and all earlier answers of this judge, at the list prices in `judges.json`.

At list prices the pilot cost about $2.05 for 3.8 Flash and $0.83 for Flash-Lite, or 0.9 and 0.4 cents per answer. For the main set, `estimate` says about $14 and
$6 for 1530 answers each, at the prices of December 2026. Harder problems may need more thinking and cost more.

## How it was built

Almost everything was made by a coding agent, Claude Code with Claude Opus 5.6: the plan, the problems, the solutions, the bugs, the tests, the
rubrics, the code, the reasons for the disagreements and this text. The author set the question and the rules of the study, chose
the judges, and decided on every paid run. The plan expected the author to read the disagreements. That was changed after the pilot, see
the change log.

So nobody but the tests has checked the labels, and nobody at all the reasons. What speaks for the labels: for every wrong solution, the tests that must
fail were written down before the tests ran (what had to be corrected afterwards is in the change log), and most problems are also tested against a second, slower implementation.

Claude wrote the solutions, so a Claude model as judge would be grading code from its own family. That is why the pilot used
judges from another one.

## License

MIT, see [LICENSE](LICENSE).
