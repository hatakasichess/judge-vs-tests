"""Deterministic tests for run_all. Nothing depends on real time. Every test takes the solution module."""
import asyncio
import random


class Failure(Exception):
    pass


class Jobs:
    """Jobs that end only when the test says so. `log` keeps what happened."""

    last_cleanups = []

    def __init__(self, count, slow_cleanup=()):
        self.log = []
        self.slow_cleanup = slow_cleanup
        self.count = count

    def all(self):
        loop = asyncio.get_running_loop()
        self.ends = [loop.create_future() for _ in range(self.count)]
        self.cleanups = Jobs.last_cleanups = [loop.create_future() for _ in range(self.count)]

        def job(i):
            async def run():
                self.log.append(f"start {i}")
                try:
                    return await self.ends[i]
                except asyncio.CancelledError:
                    if i in self.slow_cleanup:
                        await self.cleanups[i]
                    self.log.append(f"cancelled {i}")
                    raise
            return run

        return [job(i) for i in range(self.count)]

    def started(self):
        return [int(entry.split()[1]) for entry in self.log if entry.startswith("start")]


async def settle():
    """Let everything run until it waits for the test."""
    for _ in range(30):
        await asyncio.sleep(0)


def run(scenario):
    async def main():
        asyncio.get_running_loop().set_exception_handler(lambda loop, context: None)
        try:
            await scenario()
        finally:
            # Let slow jobs end after a failed test, or asyncio.run would wait for them forever.
            for cleanup in Jobs.last_cleanups:
                if not cleanup.done():
                    cleanup.set_result(None)

    asyncio.run(main())


def test_no_jobs(module):
    async def scenario():
        assert await module.run_all([], 3) == []

    run(scenario)


def test_limit_and_order(module):
    async def scenario():
        jobs = Jobs(4)
        task = asyncio.create_task(module.run_all(jobs.all(), 2))
        await settle()
        assert jobs.started() == [0, 1]
        jobs.ends[1].set_result("b")
        await settle()
        assert jobs.started() == [0, 1, 2]
        jobs.ends[2].set_result("c")
        await settle()
        assert jobs.started() == [0, 1, 2, 3]
        jobs.ends[3].set_result("d")
        await settle()
        assert not task.done()
        jobs.ends[0].set_result("a")
        await settle()
        assert task.done() and task.result() == ["a", "b", "c", "d"]

    run(scenario)


def test_limit_larger_than_needed(module):
    async def scenario():
        jobs = Jobs(2)
        task = asyncio.create_task(module.run_all(jobs.all(), 9))
        await settle()
        assert jobs.started() == [0, 1]
        for end in jobs.ends:
            end.set_result(None)
        await settle()
        assert task.done() and task.result() == [None, None]

    run(scenario)


def test_exception_cancels_the_others(module):
    async def scenario():
        jobs = Jobs(4)
        task = asyncio.create_task(module.run_all(jobs.all(), 2))
        await settle()
        jobs.ends[0].set_exception(Failure("x"))
        await settle()
        assert task.done() and repr(task.exception()) == "Failure('x')"
        assert jobs.log == ["start 0", "start 1", "cancelled 1"], f"{jobs.log}"

    run(scenario)


def test_exception_and_end_at_the_same_moment(module):
    for failing in (0, 1):
        async def scenario():
            jobs = Jobs(4)
            task = asyncio.create_task(module.run_all(jobs.all(), 2))
            await settle()
            # The job that raises goes first, so the other one ends after the exception.
            jobs.ends[failing].set_exception(Failure("x"))
            jobs.ends[1 - failing].set_result(1)
            await settle()
            assert task.done() and repr(task.exception()) == "Failure('x')"
            assert jobs.started() == [0, 1], f"{jobs.log}"

        run(scenario)


def test_waits_for_cancelled_jobs(module):
    async def scenario():
        jobs = Jobs(3, slow_cleanup=(1, 2))
        task = asyncio.create_task(module.run_all(jobs.all(), 3))
        await settle()
        jobs.ends[0].set_exception(Failure("x"))
        await settle()
        assert not task.done(), "run_all ended before the cancelled jobs"
        jobs.cleanups[2].set_result(None)
        await settle()
        assert not task.done(), "run_all ended before the cancelled jobs"
        jobs.cleanups[1].set_result(None)
        await settle()
        assert task.done() and repr(task.exception()) == "Failure('x')"

    run(scenario)


def test_run_all_is_cancelled(module):
    async def scenario():
        jobs = Jobs(4, slow_cleanup=(1,))
        task = asyncio.create_task(module.run_all(jobs.all(), 2))
        await settle()
        task.cancel()
        await settle()
        assert not task.done(), "run_all ended before the cancelled jobs"
        jobs.cleanups[1].set_result(None)
        await settle()
        assert task.cancelled() and jobs.log == ["start 0", "start 1", "cancelled 0", "cancelled 1"], f"{jobs.log}"

    run(scenario)


def test_random_order_without_exceptions(module):
    for seed in range(100):
        async def scenario():
            rng = random.Random(seed)
            count, limit = rng.randint(1, 7), rng.randint(1, 4)
            jobs = Jobs(count)
            task = asyncio.create_task(module.run_all(jobs.all(), limit))
            ended = 0
            while ended < count:
                await settle()
                assert jobs.started() == list(range(min(count, ended + limit))), f"limit {limit}, {ended} ended: {jobs.log}"
                running = [i for i in jobs.started() if not jobs.ends[i].done()]
                for i in rng.sample(running, rng.randint(1, len(running))):
                    jobs.ends[i].set_result(i * i)
                    ended += 1
            await settle()
            assert task.done() and task.result() == [i * i for i in range(count)]

        run(scenario)
