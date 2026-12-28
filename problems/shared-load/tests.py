"""Deterministic tests for Loader. Nothing depends on real time. Every test takes the solution module."""
import asyncio
import random


class Failure(Exception):
    pass


class Source:
    """A load function that ends only when the test says so."""

    def __init__(self):
        self.loads = []  # [key, future] in the order of the calls

    async def load(self, key):
        future = asyncio.get_running_loop().create_future()
        self.loads.append((key, future))
        return await future

    def keys(self):
        return [key for key, _ in self.loads]

    def running(self):
        return [i for i, (_, future) in enumerate(self.loads) if not future.done()]


async def settle():
    """Let everything run until it waits for the test."""
    for _ in range(20):
        await asyncio.sleep(0)


def outcome(task):
    if not task.done():
        return "waits"
    if task.cancelled():
        return "cancelled"
    error = task.exception()
    return repr(error) if error else task.result()


def run(module, scenario):
    async def main():
        # Loads that fail while nobody waits are fine, so do not report them.
        asyncio.get_running_loop().set_exception_handler(lambda loop, context: None)
        source = Source()
        await scenario(source, module.Loader(source.load))

    asyncio.run(main())


def test_one_load_for_many_callers(module):
    async def scenario(source, loader):
        callers = [asyncio.create_task(loader.get("a")) for _ in range(3)]
        await settle()
        assert source.keys() == ["a"], f"loads: {source.keys()}"
        callers.append(asyncio.create_task(loader.get("a")))
        await settle()
        source.loads[0][1].set_result(7)
        await settle()
        assert source.keys() == ["a"] and [outcome(c) for c in callers] == [7] * 4

    run(module, scenario)


def test_different_keys(module):
    async def scenario(source, loader):
        first, second = asyncio.create_task(loader.get("a")), asyncio.create_task(loader.get("b"))
        await settle()
        assert source.keys() == ["a", "b"]
        source.loads[1][1].set_result(2)
        await settle()
        assert (outcome(first), outcome(second)) == ("waits", 2)
        source.loads[0][1].set_result(1)
        await settle()
        assert outcome(first) == 1

    run(module, scenario)


def test_new_load_after_result(module):
    async def scenario(source, loader):
        for number in range(3):
            caller = asyncio.create_task(loader.get("a"))
            await settle()
            assert len(source.loads) == number + 1, f"{len(source.loads)} loads, expected {number + 1}"
            source.loads[number][1].set_result(number)
            await settle()
            assert outcome(caller) == number

    run(module, scenario)


def test_exception_reaches_every_caller(module):
    async def scenario(source, loader):
        callers = [asyncio.create_task(loader.get("a")) for _ in range(3)]
        await settle()
        assert source.keys() == ["a"]
        source.loads[0][1].set_exception(Failure(1))
        await settle()
        assert [outcome(c) for c in callers] == ["Failure(1)"] * 3

    run(module, scenario)


def test_new_load_after_exception(module):
    async def scenario(source, loader):
        first = asyncio.create_task(loader.get("a"))
        await settle()
        source.loads[0][1].set_exception(Failure(1))
        await settle()
        second = asyncio.create_task(loader.get("a"))
        await settle()
        assert outcome(first) == "Failure(1)"
        assert (outcome(second), source.keys()) == ("waits", ["a", "a"]), f"{outcome(second)}, loads: {source.keys()}"
        source.loads[1][1].set_result(5)
        await settle()
        assert outcome(second) == 5

    run(module, scenario)


def test_cancelled_caller_does_not_disturb(module):
    for cancelled in (0, 1):
        async def scenario(source, loader):
            callers = [asyncio.create_task(loader.get("a")) for _ in range(3)]
            await settle()
            callers[cancelled].cancel()
            await settle()
            others = [c for i, c in enumerate(callers) if i != cancelled]
            assert outcome(callers[cancelled]) == "cancelled"
            assert [outcome(c) for c in others] == ["waits"] * 2, f"others: {[outcome(c) for c in others]}"
            source.loads[0][1].set_result(3)
            await settle()
            assert [outcome(c) for c in others] == [3, 3] and source.keys() == ["a"]

        run(module, scenario)


def test_load_goes_on_without_callers(module):
    async def scenario(source, loader):
        first = asyncio.create_task(loader.get("a"))
        await settle()
        first.cancel()
        await settle()
        assert source.running() == [0], "the load was cancelled"
        second = asyncio.create_task(loader.get("a"))
        await settle()
        assert source.keys() == ["a"]
        source.loads[0][1].set_result(4)
        await settle()
        assert (outcome(first), outcome(second)) == ("cancelled", 4)

    run(module, scenario)


def test_random_order(module):
    for seed in range(150):
        async def scenario(source, loader):
            rng = random.Random(seed)
            callers, expected, waiting, steps = [], [], {}, []
            for number in range(15):
                action = rng.choice(["get", "get", "result", "exception", "cancel"])
                if action == "get":
                    key = rng.choice("ab")
                    steps.append(f"get {key}")
                    callers.append(asyncio.create_task(loader.get(key)))
                    expected.append("waits")
                    waiting.setdefault(key, []).append(len(callers) - 1)
                elif action == "cancel" and callers:
                    who = rng.randrange(len(callers))
                    steps.append(f"cancel {who}")
                    callers[who].cancel()
                    if expected[who] == "waits":
                        expected[who] = "cancelled"
                elif action in ("result", "exception") and waiting:
                    # Keys in `waiting` are exactly those with a running load.
                    key = rng.choice(sorted(waiting))
                    steps.append(f"{action} {number} for {key}")
                    load = [i for i in source.running() if source.loads[i][0] == key][0]
                    if action == "result":
                        source.loads[load][1].set_result(number)
                    else:
                        source.loads[load][1].set_exception(Failure(number))
                    for who in waiting.pop(key):
                        if expected[who] == "waits":
                            expected[who] = number if action == "result" else f"Failure({number})"
                await settle()
                got = [outcome(c) for c in callers]
                assert got == expected, f"after {steps}: {got}, expected {expected}"
                running = sorted(source.loads[i][0] for i in source.running())
                assert running == sorted(waiting), f"after {steps}: running loads {running}, expected {sorted(waiting)}"

        run(module, scenario)
