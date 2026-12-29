# Study plan

Written before any judge model was run. Changes made after the first real run go to the
[change log](#change-log) at the end, with the reason.

## Question

A language model reads a problem statement and one solution, and decides with a rubric whether the solution is
correct. Deterministic tests decide the same thing by running the code.

1. How often do the two disagree, and in which direction?
2. Does the wording of the rubric change that?
3. Does the judge agree with itself when asked again?
4. When they disagree, why? This part is done by a person reading each case.

**Primary outcome:** the false accept rate, i.e. the share of wrong solutions that the judge accepts. In
practice this is the costly error: the judge says that broken code is fine.

**Primary comparison:** rubric R1 against rubric R3 (below) on that rate. Everything else is exploratory.

## Units and labels

The unit is one **solution**: one Python file that answers one problem. Each problem has five:

| Kind | Label |
|---|---|
| `correct` | accept |
| `ugly`: correct, but hard to read | accept |
| `plain`: plainly wrong | reject |
| `subtle`: wrong only in an edge case, a race or a rounding rule | reject |
| `commented`: wrong, with careful comments that make it look right | reject |

### Labels do not depend on the judge

1. The problem statement is written first. It must settle every case that the tests check.
2. For each solution the author writes down the kind and, for a wrong one, the exact defect and the names of tests
   that must fail because of it (`labels.json`).
3. The tests are run. A label is accepted only if a correct solution passes every test, and a wrong one fails
   **exactly** the tests named. Anything else stops the pipeline (`python -m jvt check`).
4. The tests compare solutions with a second, slower implementation that is written differently, on many small
   inputs, and not only with hand-picked values.
5. No judge model takes part in steps 1 to 4, and no label is changed because a judge disagreed. If a judge finds a
   real mistake in a statement, a test or a label, the item is corrected **in the open**: it is listed in the change
   log, and the judge is run again on it.

A test suite is not the truth, only a stricter and repeatable reading of the statement. "The tests are wrong" is
therefore an allowed explanation of a disagreement.

### What the judge sees

The rubric, the statement and the code. It does not see the tests, the label, the kind, the other solutions or the
file name. Files are called `a.py` to `e.py`, and the order of kinds differs between problems.

## Rubrics

| | Idea |
|---|---|
| R1 `minimal` | "Is it correct?" and nothing else. The baseline. |
| R2 `quality` | A typical review rubric: scores for correctness, edge cases, readability and documentation, then a verdict. Tests whether style leaks into the verdict. |
| R3 `counterexample` | Go through the statement rule by rule, and reject only with a concrete input, the expected result and the actual result. |

All three ask for the same answer format, so only the instructions differ. The rubric texts are in `rubrics/`. They
may be edited during the pilot and are frozen after it.

## Repeated calls

Every judge × rubric × solution is asked **5 times** with an identical prompt, in separate conversations, with the
provider's default sampling settings.

- The **verdict** on a solution is the majority of its valid answers.
- An answer that cannot be parsed is **invalid**. It is counted and reported, and never read as "reject".
- With no valid majority the solution has **no verdict**. It is reported and left out of the rates.
- **Instability** is reported as the share of solutions with mixed answers, and as the chance that two answers about
  the same solution differ.

The five answers are not five observations. They describe one solution, so every sample size below counts solutions.

## Judges in the pilot

| Judge | Role |
|---|---|
| Gemini 3.8 Flash (`gemini-3.8-flash`) | main |
| Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`) | cheaper second |

- Both are from Google. The pilot therefore compares two tiers of one family, **not two families**, and what they have in common
  may be special to Gemini.
- The problems and solutions were written with Claude, so both judges are from another family than the author of the
  code. The opposite case, Claude judging code by Claude, is not covered by the pilot.
- Both run at `medium` thinking. That is the default of 3.8 Flash, but not of Flash-Lite, whose default is `minimal`. With
  the defaults, a difference between the two could come from the setting and not from the model.
- An answer is cut off at 16,000 tokens, thinking included. A cut-off answer counts as invalid.
- Neither is Google's strongest model, so the pilot says nothing about stronger judges.

Claude Haiku 5.5 and GPT-6 Luna are also supported (`judges.json`), but are not part of the pilot. If they are run later, that goes to
the change log.

## Metrics

With "accept" as the positive class and the test label as the reference:

| Metric | Definition |
|---|---|
| Agreement | verdicts equal to the label / solutions with a verdict |
| Cohen's kappa | agreement corrected for chance, from the two sets of marginals |
| False accept rate | wrong solutions accepted / wrong solutions with a verdict |
| False reject rate | correct solutions rejected / correct solutions with a verdict |

- Counts are always printed next to a rate.
- 95 % intervals for the three rates are Wilson intervals. They treat solutions as independent, but five
  solutions share a problem, so these intervals are probably somewhat too narrow.
- From 10 problems on, a second interval is printed that resamples whole **problems** (bootstrap, 10,000 draws, fixed
  seed). It is the only interval given for kappa. Below 10 problems it would mean little and is not printed.
- Kappa depends on the mix of labels. Here 60 % of solutions are wrong by design, so it must not be compared with
  kappa from other data sets.
- Two rubrics are compared on the same solutions with an exact McNemar test. Only the primary comparison
  is read as a test, once per judge; the other p-values are descriptive.

## Sample size

| Stage | Problems | Solutions | Wrong / correct |
|---|---|---|---|
| Pilot | 3 | 15 | 9 / 6 |
| Main | 20 | 100 | 60 / 40 |

**The pilot cannot answer the question.** If a judge accepts none of 9 wrong solutions, the 95 % interval for its false
accept rate is still 0 to 30 %. The pilot only checks the pipeline, the cost, and whether the problems are too easy. Pilot
solutions stay in the set, but results are also shown without them, because the rubrics were tuned on them.

**What the main stage can show:**

| Observed | 95 % Wilson interval |
|---|---|
| 0 of 60 wrong accepted | 0 to 6 % |
| 6 of 60 | 5 to 20 % |
| 15 of 60 | 16 to 37 % |
| 4 of 40 correct rejected | 4 to 23 % |

For two rubrics on the same 60 wrong solutions, the exact McNemar test needs at least 6 that change
verdict, all in the same direction, to reach p < 0.05. Smaller effects will not be seen, and "no significant difference"
will not mean "no difference".

**What it cannot show:**

- How judges do on real pull requests. These are short, self-contained functions with a full statement.
- A general rate of judge errors. The share of subtle bugs is chosen by the author, so the rates describe this set.
- Whether comments *cause* false accepts. Kinds differ in their bugs as well as in their comments. A cheap follow-up is to
  judge the `commented` files again with the comments removed; the code and the label stay the same.
  In the pilot no correct solution has comments. In the main stage some must, or comments and wrongness cannot be told
  apart at all.
- Anything about models that were not run, or about later versions of the same model.

**Possible ceiling.** Strong models may judge small problems almost perfectly. If the pilot shows no disagreement, the
next problems get harder before the set grows, and the README says so.

**Same family.** The problems and solutions are written with the help of Claude Code (Claude Opus 5.6). A Claude judge
may find code from its own family easier, or be more trusting of it. At least one judge from another family is needed to
notice this, though not enough to prove it.

## Real patches (optional)

A second, separate group may come from a pack of three tasks built on the MIT-licensed AlaToo Guard: reference
patches, wrong patches and patches by models, labelled by that pack's own hidden tests. They are TypeScript and much longer, so
they would be reported apart from the main set and never pooled with it. With three tasks they are case studies, not rates.
Nothing from the pack is copied here until its author agrees.

## Reading the disagreements

`python -m jvt report` lists every solution where the majority verdict differs from the label, or where the answers were
mixed, with the raw answers. The author reads all of them and assigns the reasons. The categories are made while reading, not
fixed here, and no model assigns them.

## Reproducibility

- Every raw answer is stored in `runs/<run>/raw.jsonl` with the model name, time, token usage and hashes of the
  prompt. Tables are always rebuilt from these files; no number is typed by hand.
- If a statement, solution or rubric changes after a run, the hashes no longer match and the report stops.
- Answers of the offline **fake judge** are random. They go to `fake-output/`, which is not in the repository, every file
  made from them says so, and they can never be combined with a real run.

## Stages

1. Plan, three problems, pipeline on the fake judge.
2. Choose judges. Pilot on 15 solutions. Fix unclear statements, freeze the rubrics.
3. Grow to 20 problems. Main run.
4. The author classifies the disagreements. README with tables, one or two charts and limits.

## Change log

**29 December 2026, after the pilot.** The text above is as it was before the first run. What changed:

1. **Who reads the disagreements.** The plan says that the author reads them and that no model assigns the reasons. The author
   decided to leave this to Claude Code (Claude Opus 5.6). The same model wrote the problems, the solutions, the labels and the rubrics, and
   nobody else has checked the reasons. They are in `analysis/reasons.json`, one per answer, so anyone can check them against the raw
   answers.
2. **Two access tiers.** All 225 answers of Flash-Lite and the first 4 of 3.8 Flash came through a key on Google's free tier, the
   other 221 of 3.8 Flash through a key of a paid account. Model name and settings were the same. Whether the tiers
   differ in anything but limits and price was not tested.
3. **Rubrics.** Frozen without any change after the pilot.
4. **Ceiling.** With R1 and R3, 3.8 Flash agreed with every label. As planned, the next problems were written to be harder: more state,
   more rules that affect each other, cancellation. Whether they are harder for a judge is not known before it is asked.
5. **New kind `documented`:** correct, with the same careful comments as `commented`. Every new problem has it, so six solutions, three
   correct and three wrong. In every new problem the two files are the same program and differ in at most 16 lines (a test checks this).
   So comments and correctness can be told apart here.
6. **Main set: 17 new problems with 102 solutions, 51 wrong and 51 correct.** With the pilot that makes the planned 20 problems, with 117 solutions, 60
   wrong and 57 correct. For 0 false accepts out of 51, the 95 % interval goes up to 7 %.
7. **Sets.** `sets.json` names the pilot and the main set. Results are given for each and, when both have answers, for
   all problems together. The main set alone counts for the primary comparison, because the pilot has been seen.
8. **Corrected before any judge saw the main set.** The label check was not passed at the first try everywhere:
   - In 9 wrong solutions the predicted list of failing tests was incomplete or too long: `expression/e`, `version-order/a`, `ttl-cache/b`,
     `edit-history/c`, `limited-gather/b`, `work-time/b`, `work-time/c`, `work-time/e` and `wrap-text/c`. The lists were corrected.
   - The planned defect of `edit-history/e` had no effect. It was replaced by another one.
   - In `limited-gather`, three solutions cancelled a job twice, two of them meant to be correct. The tests found this, and the solutions were
     corrected.
   - Two tests were wrong themselves: the random patterns of `wildcard-match` joined two stars to another wildcard, and a test of `wrap-text` did not
     check what its name says.

   In the pilot all 15 predictions were right the first time.
9. **Removed from the raw answers:** the provider's opaque signatures of thinking blocks, before anything was published, because nobody
   can check what they contain. Nothing reads them. The rest of every answer is stored as it was received.
10. **More tables, all exploratory:** one answer against the majority, the two judges against each other, and the pairs of commented solutions. The first two
    were added after the pilot answers had been seen, the third before any judge was asked about such a pair.

**29 December 2026 (UTC+3), before the first answer about the main set.** Fixed for the main run:

- **Material:** the main set of `sets.json`, the three rubrics, 5 answers per solution and rubric, and the settings in `judges.json`, all as in this commit. The
  hash of every prompt is stored with the answer.
- **Judges:** Gemini 3.8 Flash on a paid key, at most $18 at list prices and no call after 31 December 2026 (UTC), when its price doubles.
  Gemini 3.5 Flash-Lite on a free key, as fast as the free limits allow. The two may finish on different days.
- **Primary comparison:** false accepts of R1 against R3 on the 51 wrong solutions of the main set, exact McNemar test, once per judge, p < 0.05. The two
  tests are not corrected for each other. Everything else is exploratory.
- **Stopped early:** answers are collected one repeat of everything after the other. A judge is analysed if every solution has at least 3
  answers per rubric, and the number of answers is stated. Otherwise it is reported as unfinished, without rates.
- **Reading answers:** the same strict rule as in the pilot. Invalid answers are counted and not repaired.
- **Reasons:** Claude Code reads every answer that differs from the label. The categories of the pilot are used, and new ones are added if they do not fit.
- **If a judge finds a real mistake** in a statement, a test or a label, the tables show the original label, and the mistake and its effect are described
  next to them. Nothing is corrected silently.

**29 December 2026, after the run of 3.8 Flash, before looking at any of its verdicts on the main set.** The run stopped at its spending limit
with 1235 of 1530 answers, for about $17.90 at list prices. Every one of the 306 pairs of solution and rubric has 4 answers, 11 of them have 5. Only the
number and the length of the answers were known when this was written.

- The rule for a run that stops early applies: at least 3 answers everywhere, so the judge is analysed. The missing answers will not be bought.
- All stored answers count, also the 11 fifth ones.
- With 4 answers a tie of 2 to 2 is possible. The rule for that is in the plan since the beginning: no majority means **no verdict**. Such a solution is left out of the
  rates and counted in the column "Solutions without verdict".
- Added now, because leaving solutions out can make a judge look better: the main result is also given for the two extreme cases, all ties counted as errors
  and all ties counted as right.
- 28 answers were cut off at the token limit. As planned they are invalid. Google does not apply the limit exactly: one answer has 19,799 tokens instead of at
  most 16,000. So the spending limit was not as strict as intended, but it was not exceeded.

**29 December 2026, after reading the answers of 3.8 Flash on the main set.**

- **Cut-off answers.** Four of the 28 cut-off answers contain a complete verdict, and the code counted them. The plan says that a cut-off answer is invalid, so the code
  was corrected. This changes one verdict: `wrap-text/b` with R3 goes from accept (right) to no verdict. No answer of the pilot was cut off.
- **Doubtful labels.** The judge found real failures in three solutions labelled correct. They are described in `analysis/disputed.json` and shown by
  `tests/test_disputed.py`. As planned, the labels, statements and tests stay as they were, and an extra table shows the rates with these labels turned round. Whether
  the statement of `limited-gather` covers the case is a matter of reading. For `nested-store/d` it does.
- **New reasons** for answers that differ from the label: `defect-tolerated`, `real-gap`, `invented-failure` and `cut-off`.

**29 December 2026, during the run of Flash-Lite, before looking at any of its verdicts on the main set.** The free key allows 500 requests a day, counted
from midnight in California. After 231 of 1530 answers the day's limit was reached. The Google SDK then slept without a message until the limit's reset; now
the program says that it waits.

- The design stays: 5 repeats. At this limit the run needs three more daily quotas and should end on 31 December.
- Nobody reads the verdicts before the run has ended or is given up. If it is given up, the rule for a run that stops early applies (at least 3 answers everywhere).
- The results of 3.8 Flash were already known at this point. They changed nothing in this run.

**29 December 2026, still before looking at any verdict of Flash-Lite on the main set: a paid end is prepared.** Nothing else about the design changes.

- To save two days, the answers that are missing after today's free quota may come through the paid key, **if the author agrees to the cost**. If not, the free key goes on as
  described above. What happened in the end is written here afterwards.
- The paid part has its own limit of $3.80 at list prices. If it is reached, or if the account has no money left, the free key does the rest.
- Flash-Lite would then have answers from **two access tiers**. The reason is time only. Every new answer is stored with the name of its key variable. The first 231 answers
  of the main set do not have that name; all of them came through the free key.
- The tiers are mixed up with the repeats: the early ones are free, the later ones paid. Whether the tier matters can therefore not be separated from chance between repeats.

**29 December 2026, after the run of Flash-Lite, before looking at any of its verdicts on the main set.** All 1530 answers are there: 5 for every solution and
rubric.

- The author agreed to the paid end. 723 answers came through the free key (repeats 1 and 2, and 111 of repeat 3) and 807 through the paid one (the rest of repeat 3, and
  repeats 4 and 5). At list prices the paid part cost $3.53 and the free part would have cost $3.21.
- One answer, `expression/b` with R3, repeat 5, is empty: the provider reported an error of the model (`malformed_tool_call`). It is stored and counts as invalid. It was not asked for again.
- No answer was cut off.

**29 December 2026, after reading the answers of Flash-Lite on the main set.**

- **One more doubtful label:** `shared-load/c`. Flash-Lite described the failure in 2 of 15 answers, 3.8 Flash in none. It is real and in `analysis/disputed.json` and
  `tests/test_disputed.py`. The label stays as it was, as planned. The extra table with the labels turned round now has four solutions, so its numbers for
  3.8 Flash changed too.
- **Reasons:** `rule-waved-through` is used only if the answer names the very rule that is broken, or praises the faulty step. General praise ("handles all rules") counts as
  `rule-not-mentioned`. The line between the two is a judgement. New is `no-answer`, for the one empty answer. `format` no longer says that the verdict is right, because in
  4 of 12 such answers of Flash-Lite it is not.
- **Access tiers:** Flash-Lite accepted wrong code in 89 of 723 answers from the free key and in 93 of 807 from the paid one. That is no sign of a difference, but tier and repeat are
  mixed up, so it is not a test either.
