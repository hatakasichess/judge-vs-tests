"""The behaviour behind every label in analysis/disputed.json, so that nobody has to believe the judge or the text there."""
import asyncio
import json
import unittest

from jvt.problems import ROOT
from jvt.run_one import load


def solution(problem: str, name: str):
    return load(ROOT / "problems" / problem / "solutions" / f"{name}.py", f"disputed_{name}")


def starts_after_failure(name: str) -> bool:
    """Job 0 returns and job 1 raises in the same step, and job 0 is continued first. Does job 2 still start?"""
    async def scenario():
        ends = [asyncio.get_running_loop().create_future() for _ in range(2)]
        started = []

        async def wait_for(i):
            await ends[i]

        async def last():
            started.append(2)

        task = asyncio.create_task(solution("limited-gather", name).run_all([lambda: wait_for(0), lambda: wait_for(1), last], 2))
        for _ in range(20):
            await asyncio.sleep(0)
        ends[0].set_result(None)
        ends[1].set_exception(ValueError())
        try:
            await task
        except ValueError:
            pass
        return bool(started)

    return asyncio.run(scenario())


def count_of_none(name: str) -> int:
    store = solution("nested-store", name).Store()
    store.set("a", 1)
    store.delete("a")
    return store.count(None)


def shares_after_end(name: str) -> bool:
    """The load ends, and get() is called in the same step of the event loop. Does it return the old result?"""
    async def scenario():
        ends = []

        async def slow(key):
            ends.append(asyncio.get_running_loop().create_future())
            return await ends[-1]

        loader = solution("shared-load", name).Loader(slow)
        first = asyncio.create_task(loader.get("a"))
        for _ in range(20):
            await asyncio.sleep(0)
        ends[0].set_result("old")
        second = asyncio.create_task(loader.get("a"))
        for _ in range(20):
            await asyncio.sleep(0)
        if len(ends) > 1:
            ends[1].set_result("new")
        return await first, await second

    return asyncio.run(scenario()) == ("old", "old")


class Disputed(unittest.TestCase):
    def test_exactly_these_correct_solutions_behave_so(self):
        found = set()
        for problem, is_so in (("limited-gather", starts_after_failure), ("nested-store", lambda name: count_of_none(name) != 0),
                               ("shared-load", shares_after_end)):
            labels = json.loads((ROOT / "problems" / problem / "labels.json").read_text("utf-8"))
            found |= {f"{problem}/{name}" for name, label in labels.items() if "defect" not in label and is_so(name)}
        self.assertEqual(found, set(json.loads((ROOT / "analysis" / "disputed.json").read_text("utf-8"))))


if __name__ == "__main__":
    unittest.main()
