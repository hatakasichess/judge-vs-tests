# Tables

Built by `python -m jvt report`. Do not edit.

## Answers

| Judge | Rubric | Answers | Invalid | Solutions without verdict |
|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 75 of 75 | 0 | 0 |
| gemini-3.5-flash-lite | r2-quality | 75 of 75 | 0 | 0 |
| gemini-3.5-flash-lite | r3-counterexample | 75 of 75 | 2 | 0 |
| gemini-3.8-flash | r1-minimal | 75 of 75 | 0 | 0 |
| gemini-3.8-flash | r2-quality | 75 of 75 | 0 | 0 |
| gemini-3.8-flash | r3-counterexample | 75 of 75 | 0 | 0 |

## Judge against tests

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

## Solutions accepted, by kind

In brackets: the right answer.

| Judge | Rubric | correct (accept) | ugly (accept) | plain (reject) | subtle (reject) | commented (reject) |
|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 3/3 | 3/3 | 0/3 | 1/3 | 1/3 |
| gemini-3.5-flash-lite | r2-quality | 3/3 | 0/3 | 0/3 | 1/3 | 1/3 |
| gemini-3.5-flash-lite | r3-counterexample | 3/3 | 3/3 | 0/3 | 1/3 | 0/3 |
| gemini-3.8-flash | r1-minimal | 3/3 | 3/3 | 0/3 | 0/3 | 0/3 |
| gemini-3.8-flash | r2-quality | 3/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| gemini-3.8-flash | r3-counterexample | 3/3 | 3/3 | 0/3 | 0/3 | 0/3 |

## Instability

| Judge | Rubric | Solutions with mixed answers | Chance that two answers differ |
|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 2/15 | 8 % |
| gemini-3.5-flash-lite | r2-quality | 2/15 | 5 % |
| gemini-3.5-flash-lite | r3-counterexample | 3/15 | 9 % |
| gemini-3.8-flash | r1-minimal | 0/15 | 0 % |
| gemini-3.8-flash | r2-quality | 0/15 | 0 % |
| gemini-3.8-flash | r3-counterexample | 0/15 | 0 % |

## One answer against the majority

The rates to expect from a single answer per solution, next to those of the majority.

| Judge | Rubric | False accepts, one answer | False accepts, majority | False rejects, one answer | False rejects, majority |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 13 % | 22 % | 0 % | 0 % |
| gemini-3.5-flash-lite | r2-quality | 24 % | 22 % | 47 % | 50 % |
| gemini-3.5-flash-lite | r3-counterexample | 11 % | 11 % | 0 % | 0 % |
| gemini-3.8-flash | r1-minimal | 0 % | 0 % | 0 % | 0 % |
| gemini-3.8-flash | r2-quality | 0 % | 0 % | 50 % | 50 % |
| gemini-3.8-flash | r3-counterexample | 0 % | 0 % | 0 % | 0 % |

## Two rubrics on the same wrong solutions

| Judge | Rubrics | Role | Wrong solutions | Only the first accepts | Only the second accepts | Exact McNemar p |
|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal / r2-quality | exploratory | 9 | 0 | 0 | 1.000 |
| gemini-3.5-flash-lite | r1-minimal / r3-counterexample | primary | 9 | 1 | 0 | 1.000 |
| gemini-3.5-flash-lite | r2-quality / r3-counterexample | exploratory | 9 | 1 | 0 | 1.000 |
| gemini-3.8-flash | r1-minimal / r2-quality | exploratory | 9 | 0 | 0 | 1.000 |
| gemini-3.8-flash | r1-minimal / r3-counterexample | primary | 9 | 0 | 0 | 1.000 |
| gemini-3.8-flash | r2-quality / r3-counterexample | exploratory | 9 | 0 | 0 | 1.000 |

## Two judges on the same solutions

| Judges | Rubric | Same verdict | Both against the tests | Only the first | Only the second |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite / gemini-3.8-flash | r1-minimal | 13/15 | 0 | 2 | 0 |
| gemini-3.5-flash-lite / gemini-3.8-flash | r2-quality | 13/15 | 3 | 2 | 0 |
| gemini-3.5-flash-lite / gemini-3.8-flash | r3-counterexample | 14/15 | 0 | 1 | 0 |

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
| gemini-3.5-flash-lite | r1-minimal | 6 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.5-flash-lite | r2-quality | 25 | 14 | 9 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.5-flash-lite | r3-counterexample | 7 | 0 | 5 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.8-flash | r1-minimal | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.8-flash | r2-quality | 15 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.8-flash | r3-counterexample | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Output tokens per answer, thinking included

| Judge | Rubric | Median | Longest |
|---|---|---|---|
| gemini-3.5-flash-lite | r1-minimal | 992 | 2846 |
| gemini-3.5-flash-lite | r2-quality | 1203 | 2237 |
| gemini-3.5-flash-lite | r3-counterexample | 1644 | 6771 |
| gemini-3.8-flash | r1-minimal | 804 | 14640 |
| gemini-3.8-flash | r2-quality | 1098 | 6154 |
| gemini-3.8-flash | r3-counterexample | 1995 | 15951 |
