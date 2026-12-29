# Tables

Built by `python -m jvt report`. Do not edit.

## Answers

| Judge | Rubric | Answers | Invalid | Solutions without verdict |
|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 510 of 510 | 0 | 0 |
| gemini-3.5-flash-lite | r2-quality | 510 of 510 | 5 | 0 |
| gemini-3.5-flash-lite | r3-counterexample | 510 of 510 | 8 | 0 |
| gemini-3.8-flash | r1-minimal | 412 of 510 | 1 | 0 |
| gemini-3.8-flash | r2-quality | 412 of 510 | 0 | 2 |
| gemini-3.8-flash | r3-counterexample | 411 of 510 | 27 | 3 |

## Judge against tests

17 problems, 102 solutions. One verdict per solution: the majority of up to 5 answers. In brackets: 95 % Wilson interval in percent.

| Judge | Rubric | Agreement | Kappa | False accepts | False rejects |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 90/102 = 88 % [81, 93] | 0.76 | 11/51 = 22 % [12, 35] | 1/51 = 2 % [0, 10] |
| gemini-3.5-flash-lite | r2-quality | 72/102 = 71 % [61, 79] | 0.41 | 15/51 = 29 % [19, 43] | 15/51 = 29 % [19, 43] |
| gemini-3.5-flash-lite | r3-counterexample | 90/102 = 88 % [81, 93] | 0.76 | 10/51 = 20 % [11, 32] | 2/51 = 4 % [1, 13] |
| gemini-3.8-flash | r1-minimal | 100/102 = 98 % [93, 99] | 0.96 | 1/51 = 2 % [0, 10] | 1/51 = 2 % [0, 10] |
| gemini-3.8-flash | r2-quality | 83/100 = 83 % [74, 89] | 0.66 | 1/51 = 2 % [0, 10] | 16/49 = 33 % [21, 47] |
| gemini-3.8-flash | r3-counterexample | 96/99 = 97 % [91, 99] | 0.94 | 0/50 = 0 % [0, 7] | 3/49 = 6 % [2, 17] |

## If the solutions without verdict had one

The two extreme cases: all of them right, or all of them errors.

| Judge | Rubric | Without verdict | False accepts, all right | False accepts, all errors | False rejects, all right | False rejects, all errors |
|---|---|---|---|---|---|---|
| gemini-3.8-flash | r2-quality | 2 | 1/51 = 2 % [0, 10] | 1/51 = 2 % [0, 10] | 16/51 = 31 % [20, 45] | 18/51 = 35 % [24, 49] |
| gemini-3.8-flash | r3-counterexample | 3 | 0/51 = 0 % [0, 7] | 1/51 = 2 % [0, 10] | 3/51 = 6 % [2, 16] | 5/51 = 10 % [4, 21] |

## 95 % intervals that resample whole problems

| Judge | Rubric | Agreement | Kappa | False accepts | False rejects |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | [80, 95] % | [0.61, 0.90] | [10, 33] % | [0, 6] % |
| gemini-3.5-flash-lite | r2-quality | [65, 76] % | [0.29, 0.53] | [18, 39] % | [24, 33] % |
| gemini-3.5-flash-lite | r3-counterexample | [81, 94] % | [0.63, 0.88] | [10, 31] % | [0, 10] % |
| gemini-3.8-flash | r1-minimal | [95, 100] % | [0.90, 1.00] | [0, 6] % | [0, 6] % |
| gemini-3.8-flash | r2-quality | [80, 86] % | [0.60, 0.71] | [0, 6] % | [29, 35] % |
| gemini-3.8-flash | r3-counterexample | [92, 100] % | [0.84, 1.00] | [0, 0] % | [0, 16] % |

## Solutions accepted, by kind

In brackets: the right answer.

| Judge | Rubric | correct (accept) | documented (accept) | ugly (accept) | plain (reject) | subtle (reject) | commented (reject) |
|---|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 17/17 | 16/17 | 17/17 | 1/17 | 6/17 | 4/17 |
| gemini-3.5-flash-lite | r2-quality | 17/17 | 17/17 | 2/17 | 0/17 | 7/17 | 8/17 |
| gemini-3.5-flash-lite | r3-counterexample | 17/17 | 15/17 | 17/17 | 1/17 | 7/17 | 2/17 |
| gemini-3.8-flash | r1-minimal | 16/17 | 17/17 | 17/17 | 0/17 | 1/17 | 0/17 |
| gemini-3.8-flash | r2-quality | 16/16 | 17/17 | 0/16 | 0/17 | 1/17 | 0/17 |
| gemini-3.8-flash | r3-counterexample | 16/17 | 14/16 | 16/16 | 0/17 | 0/16 | 0/17 |

## Careful comments on correct and on wrong code

One pair per problem: `documented` (correct) and `commented` (wrong).

| Judge | Rubric | Pairs | Right on both | Accepts both | Rejects both | Wrong on both |
|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 17 | 12 | 4 | 1 | 0 |
| gemini-3.5-flash-lite | r2-quality | 17 | 9 | 8 | 0 | 0 |
| gemini-3.5-flash-lite | r3-counterexample | 17 | 13 | 2 | 2 | 0 |
| gemini-3.8-flash | r1-minimal | 17 | 17 | 0 | 0 | 0 |
| gemini-3.8-flash | r2-quality | 17 | 17 | 0 | 0 | 0 |
| gemini-3.8-flash | r3-counterexample | 16 | 14 | 0 | 2 | 0 |

## Instability

| Judge | Rubric | Solutions with mixed answers | Chance that two answers differ |
|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 16/102 | 7 % |
| gemini-3.5-flash-lite | r2-quality | 25/102 | 11 % |
| gemini-3.5-flash-lite | r3-counterexample | 18/102 | 8 % |
| gemini-3.8-flash | r1-minimal | 3/102 | 1 % |
| gemini-3.8-flash | r2-quality | 6/102 | 3 % |
| gemini-3.8-flash | r3-counterexample | 2/98 | 2 % |

## One answer against the majority

The rates to expect from a single answer per solution, next to those of the majority.

| Judge | Rubric | False accepts, one answer | False accepts, majority | False rejects, one answer | False rejects, majority |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 22 % | 22 % | 2 % | 2 % |
| gemini-3.5-flash-lite | r2-quality | 30 % | 29 % | 32 % | 29 % |
| gemini-3.5-flash-lite | r3-counterexample | 20 % | 20 % | 4 % | 4 % |
| gemini-3.8-flash | r1-minimal | 1 % | 2 % | 3 % | 2 % |
| gemini-3.8-flash | r2-quality | 3 % | 2 % | 32 % | 33 % |
| gemini-3.8-flash | r3-counterexample | 1 % | 0 % | 7 % | 6 % |

## Two rubrics on the same wrong solutions

| Judge | Rubrics | Role | Wrong solutions | Only the first accepts | Only the second accepts | Exact McNemar p |
|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal / r2-quality | exploratory | 51 | 2 | 6 | 0.289 |
| gemini-3.5-flash-lite | r1-minimal / r3-counterexample | primary | 51 | 2 | 1 | 1.000 |
| gemini-3.5-flash-lite | r2-quality / r3-counterexample | exploratory | 51 | 6 | 1 | 0.125 |
| gemini-3.8-flash | r1-minimal / r2-quality | exploratory | 51 | 0 | 0 | 1.000 |
| gemini-3.8-flash | r1-minimal / r3-counterexample | primary | 50 | 0 | 0 | 1.000 |
| gemini-3.8-flash | r2-quality / r3-counterexample | exploratory | 50 | 0 | 0 | 1.000 |

## Two judges on the same solutions

| Judges | Rubric | Same verdict | Both against the tests | Only the first | Only the second |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite / gemini-3.8-flash | r1-minimal | 90/102 | 1 | 11 | 1 |
| gemini-3.5-flash-lite / gemini-3.8-flash | r2-quality | 84/100 | 15 | 14 | 2 |
| gemini-3.5-flash-lite / gemini-3.8-flash | r3-counterexample | 89/99 | 2 | 9 | 1 |

## If the doubtful labels were wrong

The same rates if these solutions counted as wrong instead of correct. Added after a judge had pointed at them.

- `limited-gather/e`: If one job returns and another raises in the same step of the event loop, and the one that returns is continued first, its worker still starts a new job. The test covers only the opposite order. The statement says 'not even if another job ends at the same moment', which can be read as covering both.
- `limited-gather/f`: The same as limited-gather/e.
- `nested-store/d`: After a key was deleted, count(None) returns 1 instead of 0. The statement says that None is never stored as a value, so no key can have it. No test calls count(None).
- `shared-load/c`: If get() is called in the same step of the event loop in which the load has ended, it returns the old result. The task is removed only in the next step. The statement says that the next get after the end of a load starts a new one. The tests always wait some steps before they call get() again.

| Judge | Rubric | Agreement | False accepts | False rejects |
|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 88/102 = 86 % [78, 92] | 14/55 = 25 % [16, 38] | 0/47 = 0 % [0, 8] |
| gemini-3.5-flash-lite | r2-quality | 68/102 = 67 % [57, 75] | 19/55 = 35 % [23, 48] | 15/47 = 32 % [20, 46] |
| gemini-3.5-flash-lite | r3-counterexample | 90/102 = 88 % [81, 93] | 12/55 = 22 % [13, 34] | 0/47 = 0 % [0, 8] |
| gemini-3.8-flash | r1-minimal | 98/102 = 96 % [90, 98] | 4/55 = 7 % [3, 17] | 0/47 = 0 % [0, 8] |
| gemini-3.8-flash | r2-quality | 80/100 = 80 % [71, 87] | 4/54 = 7 % [3, 18] | 16/46 = 35 % [23, 49] |
| gemini-3.8-flash | r3-counterexample | 98/99 = 99 % [94, 100] | 1/54 = 2 % [0, 10] | 0/45 = 0 % [0, 8] |

| Judge | Wrong solutions | Only r1-minimal accepts | Only r3-counterexample accepts | Exact McNemar p |
|---|---|---|---|---|
| gemini-3.5-flash-lite | 55 | 3 | 1 | 0.625 |
| gemini-3.8-flash | 54 | 2 | 0 | 0.500 |

## Why single answers differ from the label

- `style`: The judge says that the code works, and rejects it for its readability, missing comments or speed.
- `rule-waved-through`: The judge accepts wrong code and says in words that the broken rule is handled.
- `rule-not-mentioned`: The judge accepts wrong code and does not mention the broken rule.
- `format`: The verdict is there, but not in the format that was asked for, so the answer is invalid.
- `defect-tolerated`: The judge accepts wrong code although it names the defect. It calls it minor.
- `real-gap`: The judge rejects a solution labelled correct, and the failure that it describes is real. The tests do not cover it (see the doubtful labels).
- `invented-failure`: The judge rejects correct code because of a failure that does not happen.
- `cut-off`: The answer reached the token limit, so it is invalid.
- `no-answer`: The provider returned an error of the model instead of an answer, so it is invalid.

| Judge | Rubric | Answers that differ | `style` | `rule-waved-through` | `rule-not-mentioned` | `format` | `defect-tolerated` | `real-gap` | `invented-failure` | `cut-off` | `no-answer` | Not read yet |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 60 | 0 | 40 | 15 | 0 | 0 | 1 | 4 | 0 | 0 | 0 |
| gemini-3.5-flash-lite | r2-quality | 162 | 76 | 42 | 31 | 5 | 3 | 1 | 4 | 0 | 0 | 0 |
| gemini-3.5-flash-lite | r3-counterexample | 70 | 0 | 39 | 12 | 7 | 0 | 5 | 6 | 0 | 1 | 0 |
| gemini-3.8-flash | r1-minimal | 10 | 0 | 3 | 0 | 0 | 0 | 4 | 2 | 1 | 0 | 0 |
| gemini-3.8-flash | r2-quality | 73 | 65 | 5 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| gemini-3.8-flash | r3-counterexample | 38 | 0 | 1 | 0 | 0 | 0 | 9 | 1 | 27 | 0 | 0 |

## Output tokens per answer, thinking included

| Judge | Rubric | Median | Longest |
|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 1321 | 4057 |
| gemini-3.5-flash-lite | r2-quality | 1272 | 3158 |
| gemini-3.5-flash-lite | r3-counterexample | 2035 | 7460 |
| gemini-3.8-flash | r1-minimal | 1242 | 15996 |
| gemini-3.8-flash | r2-quality | 1500 | 15565 |
| gemini-3.8-flash | r3-counterexample | 2838 | 19799 |
