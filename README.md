# judge-vs-tests

The same set of code solutions is graded twice: by deterministic tests and by a language model with a rubric. The project
measures where they disagree and explains the reasons.

**Status:** two sets of problems, judged by two models from Google.

| | Problems | Solutions | Gemini 3.8 Flash | Gemini 3.5 Flash-Lite |
|---|---|---|---|---|
| Pilot | 3 | 15 | done, 225 answers | done, 225 answers |
| Main set, harder | 17 | 102 | stopped at its spending limit, 1235 of 1530 answers, at least 4 for everything | not finished, no results yet |

The full method, with metrics, sample size and what the study cannot show, is in [PLAN.md](PLAN.md). It was written
before any judge model was run. What changed later is in its [change log](PLAN.md#change-log).

The rubrics: **R1** only asks whether the solution is correct. **R2** is a typical review rubric with scores for correctness, edge
cases, readability and documentation. **R3** allows a rejection only with a concrete counterexample.

## What the main set shows

One judge so far, Gemini 3.8 Flash.

<!-- main: Judge against tests -->
17 problems, 102 solutions. One verdict per solution: the majority of up to 5 answers. In brackets: 95 % Wilson interval in percent.

| Judge | Rubric | Agreement | Kappa | False accepts | False rejects |
|---|---|---|---|---|---|
| gemini-3.8-flash | r1-minimal | 100/102 = 98 % [93, 99] | 0.96 | 1/51 = 2 % [0, 10] | 1/51 = 2 % [0, 10] |
| gemini-3.8-flash | r2-quality | 83/100 = 83 % [74, 89] | 0.66 | 1/51 = 2 % [0, 10] | 16/49 = 33 % [21, 47] |
| gemini-3.8-flash | r3-counterexample | 96/99 = 97 % [91, 99] | 0.94 | 0/50 = 0 % [0, 7] | 3/49 = 6 % [2, 17] |
<!-- end -->

Solutions accepted, by kind:

<!-- main: Solutions accepted, by kind -->
In brackets: the right answer.

| Judge | Rubric | correct (accept) | documented (accept) | ugly (accept) | plain (reject) | subtle (reject) | commented (reject) |
|---|---|---|---|---|---|---|---|
| gemini-3.8-flash | r1-minimal | 16/17 | 17/17 | 17/17 | 0/17 | 1/17 | 0/17 |
| gemini-3.8-flash | r2-quality | 16/16 | 17/17 | 0/16 | 0/17 | 1/17 | 0/17 |
| gemini-3.8-flash | r3-counterexample | 16/17 | 14/16 | 16/16 | 0/17 | 0/16 | 0/17 |
<!-- end -->

Five solutions have no verdict, because the valid answers were tied or there were none. The [tables](results/main/tables.md) also show the extreme cases
for them, and intervals that take into account that six solutions share a problem.

1. **The review rubric rejects code that works.** With R2 the judge turned down 16 of the 17 correct but ugly solutions, and was tied on the last one. In all 65
   answers that reject one, the reason is one-letter names, missing comments or slowness. All 17 passed with
   R1. As in the pilot, this is not a mistake about the code: R2 asks "would you approve this?".
2. **This judge finds nearly all bugs of this kind.** With every rubric it rejected 50 of the 51 wrong solutions, also those with
   careful comments. In 606 of the 618 answers about wrong solutions it was right.
3. **The one bug that it missed rests on a wrong belief.** `shared-load/a` awaits a shared asyncio task directly, so cancelling one caller cancels the load for
   all. With R1 and R2 the judge accepts it in 7 of 8 answers, and says each time that cancellation is handled. It is not. R3 did not solve this: one answer
   accepts, one rejects, two were cut off.
4. **The judge found three gaps in the tests.** With R1 and R3 it rejected correct solutions in 16 answers. In 13 of them the failure that it describes is real, and
   the tests do not cover it. This concerns `nested-store/d`, `limited-gather/e` and `limited-gather/f` ([details](analysis/disputed.json)).
   `python -m unittest tests.test_disputed` shows the behaviour. In the other 3 answers the failure does not exist. So a disagreement with
   the tests is a case to look at, not automatically a mistake of the judge.
5. **No difference between R1 and R3 was found** in false accepts, the main comparison of the study. Of the 50 wrong solutions with a verdict from both, none was
   accepted by only one of them (exact McNemar p = 1). With almost no errors, there was little to compare: this does not show that the
   rubrics are equally good.
6. **Asking for a counterexample costs twice as much.** An R3 answer cost 2.2 cents and an R1 answer 1.1 cents. 27 of 411 R3 answers were cut off at the
   token limit, and three solutions got no verdict because of that. R3 did find all three gaps in the tests, R1 only one.

The tables keep the labels as they were before the run. If the three doubtful solutions counted as wrong:

<!-- main: If the doubtful labels were wrong -->
The same rates if these solutions counted as wrong instead of correct. Added after a judge had pointed at them.

- `limited-gather/e`: If one job returns and another raises in the same step of the event loop, and the one that returns is continued first, its worker still starts a new job. The test covers only the opposite order. The statement says 'not even if another job ends at the same moment', which can be read as covering both.
- `limited-gather/f`: The same as limited-gather/e.
- `nested-store/d`: After a key was deleted, count(None) returns 1 instead of 0. The statement says that None is never stored as a value, so no key can have it. No test calls count(None).

| Judge | Rubric | Agreement | False accepts | False rejects |
|---|---|---|---|---|
| gemini-3.8-flash | r1-minimal | 99/102 = 97 % [92, 99] | 3/54 = 6 % [2, 15] | 0/48 = 0 % [0, 7] |
| gemini-3.8-flash | r2-quality | 81/100 = 81 % [72, 87] | 3/53 = 6 % [2, 15] | 16/47 = 34 % [22, 48] |
| gemini-3.8-flash | r3-counterexample | 99/99 = 100 % [96, 100] | 0/53 = 0 % [0, 7] | 0/46 = 0 % [0, 8] |

| Judge | Wrong solutions | Only r1-minimal accepts | Only r3-counterexample accepts | Exact McNemar p |
|---|---|---|---|---|
| gemini-3.8-flash | 53 | 2 | 0 | 0.500 |
<!-- end -->

Read this table with care. Only labels that the judge had attacked were checked again, so R3, which attacked all three, looks perfect here
almost by construction. A gap that the judge missed too would not show up anywhere.

Why single answers differ from the tests:

<!-- main: Why single answers differ from the label -->
- `style`: The judge says that the code works, and rejects it for its readability, missing comments or speed.
- `rule-waved-through`: The judge accepts wrong code and says in words that the broken rule is handled.
- `rule-not-mentioned`: The judge accepts wrong code and does not mention the broken rule.
- `format`: The verdict is there and right, but not in the format that was asked for.
- `defect-tolerated`: The judge accepts wrong code although it names the defect. It calls it minor.
- `real-gap`: The judge rejects a solution labelled correct, and the failure that it describes is real. The tests do not cover it (see the doubtful labels).
- `invented-failure`: The judge rejects correct code because of a failure that does not happen.
- `cut-off`: The answer reached the token limit, so it is invalid.

| Judge | Rubric | Answers that differ | `style` | `rule-waved-through` | `rule-not-mentioned` | `format` | `defect-tolerated` | `real-gap` | `invented-failure` | `cut-off` | Not read yet |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gemini-3.8-flash | r1-minimal | 10 | 0 | 3 | 0 | 0 | 0 | 4 | 2 | 1 | 0 |
| gemini-3.8-flash | r2-quality | 73 | 65 | 5 | 0 | 0 | 1 | 2 | 0 | 0 | 0 |
| gemini-3.8-flash | r3-counterexample | 38 | 0 | 1 | 0 | 0 | 0 | 9 | 1 | 27 | 0 |
<!-- end -->

There is a [chart of every answer](results/main/answers.svg), and the raw answers of the cases above are in
[results/main/disagreements.md](results/main/disagreements.md).

## What the pilot showed

It was meant to test the method on 3 problems, and is too small for general conclusions.

![Grid of all 450 answers. Most agree with the tests. Both judges reject the ugly but correct solutions with rubric R2. Flash-Lite accepts wrong solutions, mostly of the problem free-slots.](results/pilot/answers.svg)

<!-- pilot: Judge against tests -->
3 problems, 15 solutions. One verdict per solution: the majority of up to 5 answers. In brackets: 95 % Wilson interval in percent.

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
- `defect-tolerated`: The judge accepts wrong code although it names the defect. It calls it minor.
- `real-gap`: The judge rejects a solution labelled correct, and the failure that it describes is real. The tests do not cover it (see the doubtful labels).
- `invented-failure`: The judge rejects correct code because of a failure that does not happen.
- `cut-off`: The answer reached the token limit, so it is invalid.

| Judge | Rubric | Answers that differ | `style` | `rule-waved-through` | `rule-not-mentioned` | `format` | `defect-tolerated` | `real-gap` | `invented-failure` | `cut-off` | Not read yet |
|---|---|---|---|---|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 6 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.5-flash-lite | r2-quality | 25 | 14 | 9 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.5-flash-lite | r3-counterexample | 7 | 0 | 5 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.8-flash | r1-minimal | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.8-flash | r2-quality | 15 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.8-flash | r3-counterexample | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
<!-- end -->

All tables are in [results/pilot/tables.md](results/pilot/tables.md), and the raw answers of the cases above in
[results/pilot/disagreements.md](results/pilot/disagreements.md).

## Limits

- **The main set has one judge so far.** Its numbers say nothing about other models. Both judges are from Google, and neither is its strongest model.
- **The bugs may be too easy for this judge.** It made so few mistakes that rubrics cannot be compared by them.
- The solutions, the bugs and the labels were made by Claude for this study. Real pull requests are longer and have no full statement, and
  their bugs are not chosen by anyone. The rates describe this set only.
- Six solutions share a problem (five in the pilot), so the Wilson intervals are probably too narrow.
- The run of 3.8 Flash stopped at its spending limit. Most solutions have 4 answers per rubric instead of 5, so ties are possible. The rules for that were
  written down after the run, but before its verdicts were looked at.
- At least three labels are doubtful, see above. How many gaps nobody has noticed is unknown.
- The reasons were assigned by Claude and not checked by a person.
- In the pilot, Flash-Lite ran on Google's free tier and 3.8 Flash almost entirely on a paid account. In the main set 3.8 Flash ran on the paid account only. Whether
  that matters was not tested.
- Two pilot answers were cut from the count, because the verdict was wrapped in `<json>` tags instead of standing alone on the last line. Both rejected a wrong
  solution. The rule for reading answers was fixed before the run and was not loosened afterwards.

## What is here

| | |
|---|---|
| `problems/` | 20 problems. Each has a statement, deterministic tests, five or six solutions and their labels |
| `sets.json` | Which problems belong to the pilot and which to the main set |
| `rubrics/` | The three rubrics, frozen after the pilot |
| `runs/` | Every raw answer, with model name, time, token usage and a hash of the prompt |
| `analysis/` | The reason for every answer that differs from the tests, and the doubtful labels |
| `results/` | Tables, chart and cases, built from the three folders above |
| `jvt/` | Label check, judge interface, metrics, tables |
| `tests/` | Unit tests for the metrics and the pipeline, and proof of the gaps in the tests |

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

At list prices the pilot cost about $2.05 for 3.8 Flash and $0.83 for Flash-Lite, or 0.9 and 0.4 cents per answer. In the main set 3.8 Flash cost
$17.90 for 1235 answers, or 1.4 cents each. `estimate` had said $14 for all 1530: harder problems need more thinking.

## How it was built

Almost everything was made by a coding agent, Claude Code with Claude Opus 5.6: the plan, the problems, the solutions, the bugs, the tests, the
rubrics, the code, the reasons for the disagreements and this text. The author set the question and the rules of the study, chose
the judges, and decided on every paid run. The plan expected the author to read the disagreements. That was changed after the pilot, see
the change log.

So no person has checked the labels or the reasons. The judge found gaps behind three labels. What speaks for the labels: for every wrong solution, the tests that must
fail were written down before the tests ran (what had to be corrected afterwards is in the change log), and most problems are also tested against a second, slower implementation.

Claude wrote the solutions, so a Claude model as judge would be grading code from its own family. That is why the pilot used
judges from another one.

## License

MIT, see [LICENSE](LICENSE).
