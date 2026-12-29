# Tables

Built by `python -m jvt report`. Do not edit.

## Answers

| Judge | Rubric | Answers | Invalid | Solutions without verdict |
|---|---|---|---|---|
| gemini-3.8-flash | r1-minimal | 487 of 585 | 1 | 0 |
| gemini-3.8-flash | r2-quality | 487 of 585 | 0 | 2 |
| gemini-3.8-flash | r3-counterexample | 486 of 585 | 27 | 3 |

Not finished, so without numbers: gemini-3.5-flash-lite (225 answers so far).

## Judge against tests

20 problems, 117 solutions. One verdict per solution: the majority of up to 5 answers. In brackets: 95 % Wilson interval in percent.

| Judge | Rubric | Agreement | Kappa | False accepts | False rejects |
|---|---|---|---|---|---|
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
| gemini-3.8-flash | r1-minimal | [96, 100] % | [0.91, 1.00] | [0, 5] % | [0, 5] % |
| gemini-3.8-flash | r2-quality | [80, 85] % | [0.60, 0.69] | [0, 5] % | [31, 38] % |
| gemini-3.8-flash | r3-counterexample | [93, 100] % | [0.86, 1.00] | [0, 0] % | [0, 14] % |

## Solutions accepted, by kind

In brackets: the right answer.

| Judge | Rubric | correct (accept) | documented (accept) | ugly (accept) | plain (reject) | subtle (reject) | commented (reject) |
|---|---|---|---|---|---|---|---|
| gemini-3.8-flash | r1-minimal | 19/20 | 17/17 | 20/20 | 0/20 | 1/20 | 0/20 |
| gemini-3.8-flash | r2-quality | 19/19 | 17/17 | 0/19 | 0/20 | 1/20 | 0/20 |
| gemini-3.8-flash | r3-counterexample | 19/20 | 14/16 | 19/19 | 0/20 | 0/19 | 0/20 |

## Careful comments on correct and on wrong code

One pair per problem: `documented` (correct) and `commented` (wrong).

| Judge | Rubric | Pairs | Right on both | Accepts both | Rejects both | Wrong on both |
|---|---|---|---|---|---|---|
| gemini-3.8-flash | r1-minimal | 17 | 17 | 0 | 0 | 0 |
| gemini-3.8-flash | r2-quality | 17 | 17 | 0 | 0 | 0 |
| gemini-3.8-flash | r3-counterexample | 16 | 14 | 0 | 2 | 0 |

## Instability

| Judge | Rubric | Solutions with mixed answers | Chance that two answers differ |
|---|---|---|---|
| gemini-3.8-flash | r1-minimal | 3/117 | 1 % |
| gemini-3.8-flash | r2-quality | 6/117 | 3 % |
| gemini-3.8-flash | r3-counterexample | 2/113 | 1 % |

## One answer against the majority

The rates to expect from a single answer per solution, next to those of the majority.

| Judge | Rubric | False accepts, one answer | False accepts, majority | False rejects, one answer | False rejects, majority |
|---|---|---|---|---|---|
| gemini-3.8-flash | r1-minimal | 1 % | 2 % | 3 % | 2 % |
| gemini-3.8-flash | r2-quality | 2 % | 2 % | 34 % | 35 % |
| gemini-3.8-flash | r3-counterexample | 1 % | 0 % | 6 % | 5 % |

## Two rubrics on the same wrong solutions

| Judge | Rubrics | Role | Wrong solutions | Only the first accepts | Only the second accepts | Exact McNemar p |
|---|---|---|---|---|---|---|
| gemini-3.8-flash | r1-minimal / r2-quality | exploratory | 60 | 0 | 0 | 1.000 |
| gemini-3.8-flash | r1-minimal / r3-counterexample | primary | 59 | 0 | 0 | 1.000 |
| gemini-3.8-flash | r2-quality / r3-counterexample | exploratory | 59 | 0 | 0 | 1.000 |

## If the doubtful labels were wrong

The same rates if these solutions counted as wrong instead of correct. Added after a judge had pointed at them.

- `limited-gather/e`: If one job returns and another raises in the same step of the event loop, and the one that returns is continued first, its worker still starts a new job. The test covers only the opposite order. The statement says 'not even if another job ends at the same moment', which can be read as covering both.
- `limited-gather/f`: The same as limited-gather/e.
- `nested-store/d`: After a key was deleted, count(None) returns 1 instead of 0. The statement says that None is never stored as a value, so no key can have it. No test calls count(None).

| Judge | Rubric | Agreement | False accepts | False rejects |
|---|---|---|---|---|
| gemini-3.8-flash | r1-minimal | 114/117 = 97 % [93, 99] | 3/63 = 5 % [2, 13] | 0/54 = 0 % [0, 7] |
| gemini-3.8-flash | r2-quality | 93/115 = 81 % [73, 87] | 3/62 = 5 % [2, 13] | 19/53 = 36 % [24, 49] |
| gemini-3.8-flash | r3-counterexample | 114/114 = 100 % [97, 100] | 0/62 = 0 % [0, 6] | 0/52 = 0 % [0, 7] |

| Judge | Wrong solutions | Only r1-minimal accepts | Only r3-counterexample accepts | Exact McNemar p |
|---|---|---|---|---|
| gemini-3.8-flash | 62 | 2 | 0 | 0.500 |

## Why single answers differ from the label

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
| gemini-3.8-flash | r2-quality | 88 | 80 | 5 | 0 | 0 | 1 | 2 | 0 | 0 | 0 |
| gemini-3.8-flash | r3-counterexample | 38 | 0 | 1 | 0 | 0 | 0 | 9 | 1 | 27 | 0 |

## Output tokens per answer, thinking included

| Judge | Rubric | Median | Longest |
|---|---|---|---|
| gemini-3.8-flash | r1-minimal | 1171 | 15996 |
| gemini-3.8-flash | r2-quality | 1364 | 15565 |
| gemini-3.8-flash | r3-counterexample | 2609 | 19799 |
