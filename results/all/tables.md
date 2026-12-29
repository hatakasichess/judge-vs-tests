# Tables

Built by `python -m jvt report`. Do not edit.

## Answers

| Judge | Rubric | Answers | Invalid | Solutions without verdict |
|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 585 of 585 | 0 | 0 |
| gemini-3.5-flash-lite | r2-quality | 585 of 585 | 5 | 0 |
| gemini-3.5-flash-lite | r3-counterexample | 585 of 585 | 10 | 0 |
| gemini-3.8-flash | r1-minimal | 487 of 585 | 1 | 0 |
| gemini-3.8-flash | r2-quality | 487 of 585 | 0 | 2 |
| gemini-3.8-flash | r3-counterexample | 486 of 585 | 27 | 3 |

## Judge against tests

20 problems, 117 solutions. One verdict per solution: the majority of up to 5 answers. In brackets: 95 % Wilson interval in percent.

| Judge | Rubric | Agreement | Kappa | False accepts | False rejects |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 103/117 = 88 % [81, 93] | 0.76 | 13/60 = 22 % [13, 34] | 1/57 = 2 % [0, 9] |
| gemini-3.5-flash-lite | r2-quality | 82/117 = 70 % [61, 78] | 0.40 | 17/60 = 28 % [19, 41] | 18/57 = 32 % [21, 44] |
| gemini-3.5-flash-lite | r3-counterexample | 104/117 = 89 % [82, 93] | 0.78 | 11/60 = 18 % [11, 30] | 2/57 = 4 % [1, 12] |
| gemini-3.8-flash | r1-minimal | 115/117 = 98 % [94, 100] | 0.97 | 1/60 = 2 % [0, 9] | 1/57 = 2 % [0, 9] |
| gemini-3.8-flash | r2-quality | 95/115 = 83 % [75, 88] | 0.65 | 1/60 = 2 % [0, 9] | 19/55 = 35 % [23, 48] |
| gemini-3.8-flash | r3-counterexample | 111/114 = 97 % [93, 99] | 0.95 | 0/59 = 0 % [0, 6] | 3/55 = 5 % [2, 15] |

## If the solutions without verdict had one

The two extreme cases: all of them right, or all of them errors.

| Judge | Rubric | Without verdict | False accepts, all right | False accepts, all errors | False rejects, all right | False rejects, all errors |
|---|---|---|---|---|---|---|
| gemini-3.8-flash | r2-quality | 2 | 1/60 = 2 % [0, 9] | 1/60 = 2 % [0, 9] | 19/57 = 33 % [22, 46] | 21/57 = 37 % [26, 50] |
| gemini-3.8-flash | r3-counterexample | 3 | 0/60 = 0 % [0, 6] | 1/60 = 2 % [0, 9] | 3/57 = 5 % [2, 14] | 5/57 = 9 % [4, 19] |

## 95 % intervals that resample whole problems

| Judge | Rubric | Agreement | Kappa | False accepts | False rejects |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | [81, 94] % | [0.62, 0.88] | [10, 33] % | [0, 5] % |
| gemini-3.5-flash-lite | r2-quality | [64, 76] % | [0.28, 0.51] | [18, 38] % | [26, 36] % |
| gemini-3.5-flash-lite | r3-counterexample | [83, 94] % | [0.66, 0.88] | [8, 28] % | [0, 9] % |
| gemini-3.8-flash | r1-minimal | [96, 100] % | [0.91, 1.00] | [0, 5] % | [0, 5] % |
| gemini-3.8-flash | r2-quality | [80, 85] % | [0.60, 0.69] | [0, 5] % | [31, 38] % |
| gemini-3.8-flash | r3-counterexample | [93, 100] % | [0.86, 1.00] | [0, 0] % | [0, 14] % |

## Solutions accepted, by kind

In brackets: the right answer.

| Judge | Rubric | correct (accept) | documented (accept) | ugly (accept) | plain (reject) | subtle (reject) | commented (reject) |
|---|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 20/20 | 16/17 | 20/20 | 1/20 | 7/20 | 5/20 |
| gemini-3.5-flash-lite | r2-quality | 20/20 | 17/17 | 2/20 | 0/20 | 8/20 | 9/20 |
| gemini-3.5-flash-lite | r3-counterexample | 20/20 | 15/17 | 20/20 | 1/20 | 8/20 | 2/20 |
| gemini-3.8-flash | r1-minimal | 19/20 | 17/17 | 20/20 | 0/20 | 1/20 | 0/20 |
| gemini-3.8-flash | r2-quality | 19/19 | 17/17 | 0/19 | 0/20 | 1/20 | 0/20 |
| gemini-3.8-flash | r3-counterexample | 19/20 | 14/16 | 19/19 | 0/20 | 0/19 | 0/20 |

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
| gemini-3.5-flash-lite | r1-minimal | 18/117 | 8 % |
| gemini-3.5-flash-lite | r2-quality | 27/117 | 11 % |
| gemini-3.5-flash-lite | r3-counterexample | 21/117 | 9 % |
| gemini-3.8-flash | r1-minimal | 3/117 | 1 % |
| gemini-3.8-flash | r2-quality | 6/117 | 3 % |
| gemini-3.8-flash | r3-counterexample | 2/113 | 1 % |

## One answer against the majority

The rates to expect from a single answer per solution, next to those of the majority.

| Judge | Rubric | False accepts, one answer | False accepts, majority | False rejects, one answer | False rejects, majority |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 20 % | 22 % | 2 % | 2 % |
| gemini-3.5-flash-lite | r2-quality | 29 % | 28 % | 34 % | 32 % |
| gemini-3.5-flash-lite | r3-counterexample | 19 % | 18 % | 4 % | 4 % |
| gemini-3.8-flash | r1-minimal | 1 % | 2 % | 3 % | 2 % |
| gemini-3.8-flash | r2-quality | 2 % | 2 % | 34 % | 35 % |
| gemini-3.8-flash | r3-counterexample | 1 % | 0 % | 6 % | 5 % |

## Two rubrics on the same wrong solutions

| Judge | Rubrics | Role | Wrong solutions | Only the first accepts | Only the second accepts | Exact McNemar p |
|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal / r2-quality | exploratory | 60 | 2 | 6 | 0.289 |
| gemini-3.5-flash-lite | r1-minimal / r3-counterexample | primary | 60 | 3 | 1 | 0.625 |
| gemini-3.5-flash-lite | r2-quality / r3-counterexample | exploratory | 60 | 7 | 1 | 0.070 |
| gemini-3.8-flash | r1-minimal / r2-quality | exploratory | 60 | 0 | 0 | 1.000 |
| gemini-3.8-flash | r1-minimal / r3-counterexample | primary | 59 | 0 | 0 | 1.000 |
| gemini-3.8-flash | r2-quality / r3-counterexample | exploratory | 59 | 0 | 0 | 1.000 |

## Two judges on the same solutions

| Judges | Rubric | Same verdict | Both against the tests | Only the first | Only the second |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite / gemini-3.8-flash | r1-minimal | 103/117 | 1 | 13 | 1 |
| gemini-3.5-flash-lite / gemini-3.8-flash | r2-quality | 97/115 | 18 | 16 | 2 |
| gemini-3.5-flash-lite / gemini-3.8-flash | r3-counterexample | 103/114 | 2 | 10 | 1 |

## If the doubtful labels were wrong

The same rates if these solutions counted as wrong instead of correct. Added after a judge had pointed at them.

- `limited-gather/e`: If one job returns and another raises in the same step of the event loop, and the one that returns is continued first, its worker still starts a new job. The test covers only the opposite order. The statement says 'not even if another job ends at the same moment', which can be read as covering both.
- `limited-gather/f`: The same as limited-gather/e.
- `nested-store/d`: After a key was deleted, count(None) returns 1 instead of 0. The statement says that None is never stored as a value, so no key can have it. No test calls count(None).
- `shared-load/c`: If get() is called in the same step of the event loop in which the load has ended, it returns the old result. The task is removed only in the next step. The statement says that the next get after the end of a load starts a new one. The tests always wait some steps before they call get() again.

| Judge | Rubric | Agreement | False accepts | False rejects |
|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 101/117 = 86 % [79, 91] | 16/64 = 25 % [16, 37] | 0/53 = 0 % [0, 7] |
| gemini-3.5-flash-lite | r2-quality | 78/117 = 67 % [58, 75] | 21/64 = 33 % [23, 45] | 18/53 = 34 % [23, 47] |
| gemini-3.5-flash-lite | r3-counterexample | 104/117 = 89 % [82, 93] | 13/64 = 20 % [12, 32] | 0/53 = 0 % [0, 7] |
| gemini-3.8-flash | r1-minimal | 113/117 = 97 % [92, 99] | 4/64 = 6 % [2, 15] | 0/53 = 0 % [0, 7] |
| gemini-3.8-flash | r2-quality | 92/115 = 80 % [72, 86] | 4/63 = 6 % [2, 15] | 19/52 = 37 % [25, 50] |
| gemini-3.8-flash | r3-counterexample | 113/114 = 99 % [95, 100] | 1/63 = 2 % [0, 8] | 0/51 = 0 % [0, 7] |

| Judge | Wrong solutions | Only r1-minimal accepts | Only r3-counterexample accepts | Exact McNemar p |
|---|---|---|---|---|
| gemini-3.5-flash-lite | 64 | 4 | 1 | 0.375 |
| gemini-3.8-flash | 63 | 2 | 0 | 0.500 |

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
| gemini-3.5-flash-lite | r1-minimal | 66 | 0 | 43 | 18 | 0 | 0 | 1 | 4 | 0 | 0 | 0 |
| gemini-3.5-flash-lite | r2-quality | 187 | 90 | 51 | 33 | 5 | 3 | 1 | 4 | 0 | 0 | 0 |
| gemini-3.5-flash-lite | r3-counterexample | 77 | 0 | 44 | 12 | 9 | 0 | 5 | 6 | 0 | 1 | 0 |
| gemini-3.8-flash | r1-minimal | 10 | 0 | 3 | 0 | 0 | 0 | 4 | 2 | 1 | 0 | 0 |
| gemini-3.8-flash | r2-quality | 88 | 80 | 5 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| gemini-3.8-flash | r3-counterexample | 38 | 0 | 1 | 0 | 0 | 0 | 9 | 1 | 27 | 0 | 0 |

## Output tokens per answer, thinking included

| Judge | Rubric | Median | Longest |
|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 1283 | 4057 |
| gemini-3.5-flash-lite | r2-quality | 1261 | 3158 |
| gemini-3.5-flash-lite | r3-counterexample | 1978 | 7460 |
| gemini-3.8-flash | r1-minimal | 1171 | 15996 |
| gemini-3.8-flash | r2-quality | 1364 | 15565 |
| gemini-3.8-flash | r3-counterexample | 2609 | 19799 |
