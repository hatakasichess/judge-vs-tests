"""Deterministic tests for SeatPool. Every test takes the solution module.

There is no real time and no randomness. The store gives way to other coroutines a chosen number of times on every
call (`asyncio.sleep(0)`), so each list of delays is one fixed way for the calls to overlap.
"""
import asyncio
from itertools import permutations, product

TIMEOUT = 5  # Only reached if a solution hangs.


class Store:
    def __init__(self, data=None, delays=(1,)):
        self.data = dict(data or {})
        self.delays = delays
        self.calls = 0
        self.fail_at = set()

    async def _wait(self):
        number = self.calls
        self.calls += 1
        for _ in range(self.delays[number % len(self.delays)]):
            await asyncio.sleep(0)
        if number in self.fail_at:
            raise ConnectionError("store is not available")

    async def get(self, event):
        await self._wait()
        return self.data.get(event)

    async def set(self, event, taken):
        await self._wait()
        self.data[event] = taken


def run(coroutine):
    async def limited():
        return await asyncio.wait_for(coroutine, TIMEOUT)

    return asyncio.run(limited())


async def outcome(coroutine):
    """The result of a call, with ValueError as a value."""
    try:
        return await coroutine
    except ValueError:
        return "ValueError"


def oracle(taken, capacity, operations):
    """Results and final number when the operations run one after another."""
    results = []
    for name, count in operations:
        if name == "reserve":
            fits = taken + count <= capacity
            taken += count if fits else 0
            results.append(fits)
        elif count > taken:
            results.append("ValueError")
        else:
            taken -= count
            results.append(None)
    return results, taken


def expect_some_order(module, taken, capacity, operations, delays):
    """Run all operations at once and look for an order that explains the result."""

    async def scenario():
        store = Store({"e": taken}, delays)
        pool = module.SeatPool(store, capacity)
        results = await asyncio.gather(*(outcome(getattr(pool, name)("e", count)) for name, count in operations))
        return list(results), store.data["e"]

    got = run(scenario())
    for order in permutations(range(len(operations))):
        results, final = oracle(taken, capacity, [operations[i] for i in order])
        in_place = [None] * len(operations)
        for position, i in enumerate(order):
            in_place[i] = results[position]
        if (in_place, final) == got:
            return
    raise AssertionError(
        f"{operations} at once, {taken} of {capacity} taken, delays {delays}: got {got}, which no order explains"
    )


def test_one_call_at_a_time(module):
    async def scenario():
        store = Store()
        pool = module.SeatPool(store, 10)
        assert await pool.reserve("e", 4) is True
        assert store.data == {"e": 4}
        assert await pool.reserve("e", 6) is True
        await pool.cancel("e", 3)
        assert store.data == {"e": 7}

    run(scenario())


def test_not_enough_seats(module):
    async def scenario():
        store = Store({"e": 8})
        pool = module.SeatPool(store, 10)
        assert await pool.reserve("e", 3) is False
        assert store.data == {"e": 8}
        assert await pool.reserve("new", 11) is False
        assert await pool.reserve("e", 2) is True
        assert await pool.reserve("e", 1) is False

    run(scenario())


def test_cancel_more_than_taken(module):
    async def scenario():
        store = Store({"e": 2})
        pool = module.SeatPool(store, 10)
        assert await outcome(pool.cancel("e", 3)) == "ValueError"
        assert await outcome(pool.cancel("new", 1)) == "ValueError"
        assert store.data["e"] == 2

    run(scenario())


def test_count_below_one(module):
    async def scenario():
        store = Store({"e": 2})
        pool = module.SeatPool(store, 10)
        for count in (0, -1):
            assert await outcome(pool.reserve("e", count)) == "ValueError"
            assert await outcome(pool.cancel("e", count)) == "ValueError"
        assert store.data == {"e": 2}

    run(scenario())


def test_overlapping_reservations(module):
    for delays in product(range(3), repeat=4):
        expect_some_order(module, 0, 2, [("reserve", 1)] * 3, delays)


def test_overlapping_cancellations(module):
    for delays in product(range(3), repeat=4):
        expect_some_order(module, 5, 10, [("cancel", 1), ("cancel", 2)], delays)


def test_reservation_overlapping_cancellation(module):
    for delays in product(range(3), repeat=4):
        expect_some_order(module, 5, 10, [("reserve", 2), ("cancel", 1)], delays)
        expect_some_order(module, 5, 10, [("cancel", 1), ("reserve", 2)], delays)


def test_all_small_sets_of_overlapping_calls(module):
    kinds = [("reserve", 1), ("reserve", 2), ("cancel", 1), ("cancel", 2)]
    for operations in product(kinds, repeat=3):
        for taken in (0, 1, 3):
            for delays in ((0, 1), (1, 0), (1, 1, 2), (2, 0, 1)):
                expect_some_order(module, taken, 3, list(operations), delays)


def test_other_events_do_not_wait(module):
    async def scenario():
        gate = asyncio.Event()

        class SlowForA(Store):
            async def get(self, event):
                if event == "a":
                    await gate.wait()
                return await super().get(event)

        store = SlowForA({"b": 1})
        pool = module.SeatPool(store, 10)
        slow = asyncio.ensure_future(pool.reserve("a", 1))
        for _ in range(5):
            await asyncio.sleep(0)
        assert await pool.reserve("b", 1) is True
        await pool.cancel("b", 2)
        assert store.data == {"b": 0}
        assert not slow.done()
        gate.set()
        assert await slow is True

    run(scenario())


def test_store_errors(module):
    async def scenario(name, failing_call):
        store = Store({"e": 5})
        store.fail_at = {failing_call}
        pool = module.SeatPool(store, 10)
        try:
            await getattr(pool, name)("e", 1)
        except ConnectionError:
            pass
        else:
            raise AssertionError(f"{name} hid the exception of the store")
        assert store.data == {"e": 5}
        assert await pool.reserve("e", 1) is True
        await pool.cancel("e", 2)
        assert store.data == {"e": 4}

    for name in ("reserve", "cancel"):
        for failing_call in (0, 1):
            run(scenario(name, failing_call))
