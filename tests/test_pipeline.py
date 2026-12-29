import dataclasses
import difflib
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from jvt import __main__ as cli
from jvt import analyze, judge
from jvt.estimate import estimate
from jvt.problems import KINDS, check_labels, load_problems, load_sets

ALL_PROBLEMS = load_problems()
PROBLEMS = [p for p in ALL_PROBLEMS if p.name in load_sets()["pilot"]]
RUBRICS = judge.load_rubrics()


class ScriptedJudge:
    """Gives the answer that `decide(prompt)` returns."""

    name = "scripted"
    is_fake = True

    def __init__(self, decide):
        self.decide = decide
        self.prompts = []

    def ask(self, prompt, call):
        self.prompts.append(prompt)
        return judge.Reply(self.decide(prompt), "scripted")


def answer(verdict):
    return "Some thoughts.\n" + json.dumps({"verdict": verdict, "reason": "x"})


def run(decide, repeats=1, problems=PROBLEMS):
    with tempfile.TemporaryDirectory() as folder:
        scripted = ScriptedJudge(decide)
        judge.collect(scripted, problems, RUBRICS, repeats, Path(folder))
        return scripted, judge.read_answers(Path(folder))


class Labels(unittest.TestCase):
    def test_wrong_label_is_found(self):
        problem = PROBLEMS[0]
        good = next(s for s in problem.solutions if s.kind == "correct")
        mislabelled = dataclasses.replace(good, expected_failures=("test_example",))
        self.assertEqual(check_labels([dataclasses.replace(problem, solutions=(good,))]), [])
        found = check_labels([dataclasses.replace(problem, solutions=(mislabelled,))])
        self.assertEqual(len(found), 1)
        self.assertIn(good.key, found[0])


class ParseVerdict(unittest.TestCase):
    def test_last_line_counts(self):
        self.assertEqual(judge.parse_verdict(answer("accept")), "accept")
        self.assertEqual(judge.parse_verdict('{"verdict": "accept"}\nNo, wait.\n{"verdict": "reject"}\n\n'), "reject")
        self.assertEqual(judge.parse_verdict('```json\n{"verdict": "reject", "reason": ""}\n```'), "reject")

    def test_everything_else_is_invalid(self):
        for text in ("", "accept", '{"verdict": "Accept"}', '{"verdict": true}', "[1]", '{"verdict": "accept"',
                     '{"verdict": "accept"}\nHope this helps!', '{"verdict": ["accept"]}'):
            self.assertIsNone(judge.parse_verdict(text), text)


class Prompt(unittest.TestCase):
    def test_nothing_about_the_label_is_shown(self):
        for problem in ALL_PROBLEMS:
            for solution in problem.solutions:
                prompt = judge.build_prompt("RUBRIC", problem.spec, solution.code)
                # Exactly the rubric, the statement and the code, and nothing that was added to them.
                rest = prompt.replace("RUBRIC", "").replace(problem.spec.strip(), "").replace(solution.code.strip(), "")
                self.assertEqual(rest.split(), ["<statement>", "</statement>", "<solution>", "</solution>"])
                for word in (*KINDS, "bug", "wrong", "test_"):
                    self.assertNotIn(word, solution.code.lower().replace("incorrect", ""), solution.key)

    def test_order_of_kinds_differs(self):
        orders = {tuple(s.kind for s in p.solutions) for p in ALL_PROBLEMS}
        self.assertEqual(len(orders), len(ALL_PROBLEMS))
        for problem in ALL_PROBLEMS:
            # The pilot has no correct solution with comments, see PLAN.md.
            kinds = [kind for kind in KINDS if kind != "documented" or problem not in PROBLEMS]
            self.assertEqual(sorted(s.kind for s in problem.solutions), sorted(kinds))

    def test_pairs_with_comments_are_almost_the_same(self):
        for problem in ALL_PROBLEMS:
            kinds = {s.kind: s.code.splitlines() for s in problem.solutions}
            if "documented" in kinds:
                changed = [
                    line for line in difflib.ndiff(kinds["documented"], kinds["commented"]) if line.startswith(("+ ", "- "))
                ]
                self.assertTrue(0 < len(changed) <= 16, f"{problem.name}: {len(changed)} lines differ")

    def test_every_problem_is_in_one_set(self):
        names = [name for names in load_sets().values() for name in names]
        self.assertEqual(sorted(names), sorted(p.name for p in ALL_PROBLEMS))


class Collect(unittest.TestCase):
    def test_resumes_without_asking_twice(self):
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            first = ScriptedJudge(lambda prompt: answer("accept"))
            self.assertEqual(judge.collect(first, PROBLEMS, RUBRICS, 1, folder), 15 * len(RUBRICS))
            before = (folder / "raw.jsonl").read_text("utf-8")
            second = ScriptedJudge(lambda prompt: answer("reject"))
            self.assertEqual(judge.collect(second, PROBLEMS, RUBRICS, 2, folder), 15 * len(RUBRICS))
            self.assertTrue((folder / "raw.jsonl").read_text("utf-8").startswith(before))

    def test_budget_stops_new_calls_and_counts_stored_answers(self):
        with tempfile.TemporaryDirectory() as name:
            scripted = ScriptedJudge(lambda prompt: answer("accept"))
            scripted.cost = scripted.max_cost = lambda _: 1.0
            self.assertEqual(judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name), max_usd=3), 3)
            self.assertEqual(judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name), max_usd=5), 2)
            self.assertEqual(judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name), max_usd=5), 0)
            self.assertEqual(judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name), max_calls=4), 4)

    def test_budget_holds_with_calls_at_the_same_time(self):
        with tempfile.TemporaryDirectory() as name:
            scripted = ScriptedJudge(lambda prompt: answer("accept"))
            scripted.cost, scripted.max_cost = lambda record: 1.0, lambda prompt: 3.0
            # Cheaper than feared, so calls go on until one more long answer would not fit: 1 * 8 + 3 > 10.
            self.assertEqual(judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name), max_usd=10, workers=4), 8)

    def test_budget_of_one_key_ignores_answers_from_another(self):
        with tempfile.TemporaryDirectory() as name:
            scripted = ScriptedJudge(lambda prompt: answer("accept"))
            scripted.cost = scripted.max_cost = lambda _: 1.0
            scripted.key_name = "FREE"
            self.assertEqual(judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name), max_calls=7), 7)
            scripted.key_name = "PAID"
            for expected in (3, 0):  # A second run gets no fresh budget.
                self.assertEqual(judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name), max_usd=30, max_usd_key=3), expected)
            keys = [record["key"] for record in judge.read_answers(Path(name))]
            self.assertEqual(keys, ["FREE"] * 7 + ["PAID"] * 3)
            self.assertEqual(judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name), max_usd=11, max_usd_key=9), 1)

    def test_calls_a_minute(self):
        with tempfile.TemporaryDirectory() as name, mock.patch.object(judge.time, "sleep") as sleep, \
                mock.patch.object(judge.time, "monotonic", return_value=100.0):
            scripted = ScriptedJudge(lambda prompt: answer("accept"))
            judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name), max_calls=3, per_minute=4)
            self.assertEqual([call.args[0] for call in sleep.call_args_list], [0.0, 15.0, 15.0])

    def test_answers_before_an_error_are_kept(self):
        def decide(prompt):
            if len(scripted.prompts) == 4:
                raise ConnectionError("no network")
            return answer("accept")

        with tempfile.TemporaryDirectory() as name:
            scripted = ScriptedJudge(decide)
            with self.assertRaises(ConnectionError):
                judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name))
            self.assertEqual(len(judge.read_answers(Path(name))), 3)
            self.assertEqual(judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name), workers=4), 42)
            keys = [judge.answer_key(record) for record in judge.read_answers(Path(name))]
            self.assertEqual(len(set(keys)), 45)

    def test_waits_for_the_rate_limit_and_asks_again(self):
        def decide(prompt):
            if len(scripted.prompts) in (3, 4, 9):
                raise judge.RateLimited(3600, "500 a day")
            return answer("accept")

        for workers in (1, 4):
            with tempfile.TemporaryDirectory() as name, mock.patch.object(judge, "wait_visibly") as wait:
                scripted = ScriptedJudge(decide)
                self.assertEqual(judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(name), workers=workers), 45)
                self.assertEqual(len({judge.answer_key(record) for record in judge.read_answers(Path(name))}), 45)
                self.assertIn(mock.call(3600, "500 a day"), wait.call_args_list)

    def test_gives_up_when_waiting_does_not_help(self):
        def decide(prompt):
            raise judge.RateLimited(1, "no")

        with tempfile.TemporaryDirectory() as name, mock.patch.object(judge, "wait_visibly") as wait:
            with self.assertRaises(judge.RateLimited):
                judge.collect(ScriptedJudge(decide), PROBLEMS, RUBRICS, 1, Path(name), workers=4)
            self.assertEqual(wait.call_count, judge.MAX_WAITS)

    def test_fake_answers_do_not_go_to_runs(self):
        self.assertNotIn(judge.RUNS, judge.run_folder("fake", True).parents)
        ignored = (judge.ROOT / ".gitignore").read_text("utf-8").split()
        self.assertIn("fake-output/", ignored)


class LastDay(unittest.TestCase):
    def test_no_call_starts_after_it(self):
        for day, calls in (("2026-12-31", 0), ("2027-01-01", 45)):
            with tempfile.TemporaryDirectory() as folder, mock.patch.object(judge, "today", return_value="2027-01-01"):
                scripted = ScriptedJudge(lambda prompt: answer("accept"))
                self.assertEqual(judge.collect(scripted, PROBLEMS, RUBRICS, 1, Path(folder), last_day=day), calls)


class Estimate(unittest.TestCase):
    PRICE = {"input": 0, "output": 2}

    def test_only_missing_calls_cost_money(self):
        _, records = run(lambda prompt: answer("accept"))
        records = [{**record, "usage": {"output_tokens": 1000}} for record in records]
        self.assertEqual(estimate(records, PROBLEMS, RUBRICS, 1, self.PRICE), (0, 0.0))
        calls, dollars = estimate(records, PROBLEMS, RUBRICS, 3, self.PRICE)
        self.assertEqual(calls, 2 * 15 * len(RUBRICS))
        self.assertAlmostEqual(dollars, calls * 1000 * 2 / 1_000_000)

    def test_needs_stored_answers(self):
        with self.assertRaisesRegex(ValueError, "nothing to estimate"):
            estimate([], PROBLEMS, RUBRICS, 5, self.PRICE)


class Report(unittest.TestCase):
    def tables(self, decide, fake=True, repeats=1):
        _, records = run(decide, repeats)
        return analyze.build_report(records, PROBLEMS, RUBRICS, fake)

    def test_known_verdicts_give_known_numbers(self):
        labels = {s.code.strip(): s for p in PROBLEMS for s in p.solutions}

        def decide(prompt):
            solution = labels[prompt.split("<solution>\n")[1].split("\n</solution>")[0]]
            return answer("accept" if solution.is_correct or solution.kind == "commented" else "reject")

        files = self.tables(decide)
        # 3 of 9 wrong accepted, 0 of 6 correct rejected. p_e = (6*9 + 9*6) / 225 = 0.48, kappa = 0.32 / 0.52.
        row = "| scripted | r1-minimal | 12/15 = 80 % [55, 93] | 0.62 | 3/9 = 33 % [12, 65] | 0/6 = 0 % [0, 39] |"
        self.assertIn(row, files["tables.md"])
        self.assertIn("| scripted | r1-minimal | 3/3 | 3/3 | 0/3 | 0/3 | 3/3 |", files["tables.md"])
        self.assertEqual(files["disagreements.md"].count("(`commented`)"), 3 * len(RUBRICS))
        self.assertNotIn("(`plain`)", files["disagreements.md"])

    def test_invalid_answers_are_not_rejections(self):
        files = self.tables(lambda prompt: "I cannot decide.")
        self.assertIn("| scripted | r1-minimal | 15 of 15 | 15 | 15 |", files["tables.md"])
        self.assertIn("| scripted | r1-minimal | 0/0 | not defined | 0/0 | 0/0 |", files["tables.md"])

    def test_fake_tables_say_so_in_every_heading(self):
        files = self.tables(lambda prompt: answer("accept"))
        for name, text in files.items():
            self.assertIn("NOT A RESULT", text)
            if name.endswith(".svg"):
                continue
            headings = [line for line in text.splitlines() if line.startswith("## ")]
            self.assertTrue(headings and all(line.startswith("## FAKE: ") for line in headings))

    def test_reasons_are_counted_and_checked(self):
        _, records = run(lambda prompt: answer("accept"))
        first = "scripted/free-slots/a/r1-minimal/1"
        reasons = ({"missed": "x"}, {first: "missed"})
        tables = analyze.build_report(records, PROBLEMS, RUBRICS, True, reasons)["tables.md"]
        self.assertIn("| scripted | r1-minimal | 9 | 1 | 8 |", tables)
        with self.assertRaisesRegex(ValueError, "agree with the label"):
            analyze.build_report(records, PROBLEMS, RUBRICS, True, ({"missed": "x"}, {first.replace("/a/", "/e/"): "missed"}))

    def test_ties_have_no_verdict_and_two_extreme_cases(self):
        turns = iter(range(10**6))
        _, records = run(lambda prompt: answer("accept" if next(turns) < 45 else "reject"), repeats=2)
        tables = analyze.build_report(records, PROBLEMS, RUBRICS, True)["tables.md"]
        self.assertIn("| scripted | r1-minimal | 30 of 30 | 0 | 15 |", tables)
        self.assertIn("| scripted | r1-minimal | 15 | 0/9 = 0 % [0, 30] | 9/9 = 100 % [70, 100] | 0/6 = 0 % [0, 39] | 6/6 = 100 % [61, 100] |", tables)

    def test_cut_off_answer_is_invalid_even_with_a_verdict(self):
        for raw in ({"status": "incomplete"}, {"stop_reason": "max_tokens"}):
            self.assertIsNone(judge.verdict_of({"text": answer("accept"), "raw": raw}))
        for raw in ({"status": "completed"}, {"stop_reason": "end_turn"}, None):
            self.assertEqual(judge.verdict_of({"text": answer("accept"), "raw": raw}), "accept")

    def test_doubtful_label_is_turned_round_only_in_its_own_table(self):
        _, records = run(lambda prompt: answer("accept"))
        key = next(s.key for p in PROBLEMS for s in p.solutions if s.is_correct)
        plain = analyze.build_report(records, PROBLEMS, RUBRICS, True)["tables.md"]
        tables = analyze.build_report(records, PROBLEMS, RUBRICS, True, disputed={key: "why"})["tables.md"]
        before, own = tables.split("## FAKE: If the doubtful labels were wrong")
        self.assertTrue(plain.startswith(before.strip()))
        self.assertIn("| scripted | r1-minimal | 5/15 = 33 % [15, 58] | 10/10 = 100 % [72, 100] | 0/5 = 0 % [0, 43] |", own)

    def test_unfinished_judge_gets_no_numbers(self):
        _, first = run(lambda prompt: answer("accept"), repeats=3)
        second = [{**record, "judge": "late"} for record in first[:50]]
        tables = analyze.build_report(first + second, PROBLEMS, RUBRICS, True, min_answers=3)["tables.md"]
        self.assertIn("without numbers: late (50 answers so far)", tables)
        self.assertNotIn("| late", tables)
        self.assertEqual(analyze.build_report(second, PROBLEMS, RUBRICS, True, min_answers=3), {})

    def test_pairs_with_comments(self):
        self.assertNotIn("Accepts both", self.tables(lambda prompt: answer("accept"))["tables.md"])
        _, records = run(lambda prompt: answer("accept"), problems=ALL_PROBLEMS)
        tables = analyze.build_report(records, ALL_PROBLEMS, RUBRICS, True)["tables.md"]
        n = len(ALL_PROBLEMS) - len(PROBLEMS)
        self.assertIn(f"| scripted | r1-minimal | {n} | 0 | {n} | 0 | 0 |", tables)

    def test_two_judges(self):
        _, first = run(lambda prompt: answer("accept"))
        _, second = run(lambda prompt: answer("reject" if "def split_amount" in prompt else "accept"))
        second = [{**record, "judge": "z"} for record in second]
        tables = analyze.build_report(first + second, PROBLEMS, RUBRICS, True)["tables.md"]
        # They differ on the 5 solutions of split-amount: 3 are wrong, 2 correct. Both accept the 6 other wrong ones.
        self.assertIn("| scripted / z | r1-minimal | 10/15 | 6 | 3 | 2 |", tables)

    def test_chart_shows_every_answer(self):
        svg = self.tables(lambda prompt: answer("accept"), repeats=2)["answers.svg"]
        # 2 answers x 3 rubrics on 9 wrong and 6 correct solutions, and one square of each in the legend.
        self.assertEqual(svg.count('fill="#f47230"'), 2 * 3 * 9 + 1)
        self.assertEqual(svg.count('fill="#c2c2c2"'), 2 * 3 * 6 + 1)

    def test_fake_answers_cannot_enter_a_real_report(self):
        with self.assertRaisesRegex(ValueError, "must not be mixed"):
            self.tables(lambda prompt: answer("accept"), fake=False)

    def test_changed_rubric_stops_the_report(self):
        _, records = run(lambda prompt: answer("accept"))
        changed = {name: text + " " for name, text in RUBRICS.items()}
        with self.assertRaises(analyze.StaleAnswers):
            analyze.build_report(records, PROBLEMS, changed, True)

    def test_same_call_stored_twice(self):
        _, records = run(lambda prompt: answer("accept"))
        with self.assertRaisesRegex(ValueError, "stored twice"):
            analyze.build_report([*records, records[0]], PROBLEMS, RUBRICS, True)

    def test_problem_bootstrap_only_with_enough_problems(self):
        heading = "resample whole problems"
        self.assertNotIn(heading, self.tables(lambda prompt: answer("accept"))["tables.md"])
        with mock.patch.object(analyze, "MIN_PROBLEMS_FOR_BOOTSTRAP", 3):
            self.assertIn(heading, self.tables(lambda prompt: answer("accept"))["tables.md"])


class Readme(unittest.TestCase):
    TABLES = "# Tables\n\n## One\n\n| 1 |\n\n## Two\n\n| 2 |\n"

    def fill(self, text, set_name="pilot"):
        with tempfile.TemporaryDirectory() as folder:
            readme = Path(folder) / "README.md"
            readme.write_text(text, "utf-8")
            cli.fill_readme(set_name, self.TABLES, readme)
            return readme.read_text("utf-8")

    def test_only_the_marked_place_changes(self):
        before = "a\n<!-- pilot: One -->\nold\n<!-- end -->\nb\n<!-- main: One -->\nold\n<!-- end -->\n"
        after = "a\n<!-- pilot: One -->\n| 1 |\n<!-- end -->\nb\n<!-- main: One -->\nold\n<!-- end -->\n"
        self.assertEqual(self.fill(before), after)
        self.assertEqual(self.fill(after), after)

    def test_unknown_table_is_an_error(self):
        with self.assertRaises(IndexError):
            self.fill("<!-- pilot: Three -->\n<!-- end -->")



if __name__ == "__main__":
    unittest.main()
