import asyncio
from collections import defaultdict


class SeatPool:
    def __init__(self, store, capacity):
        self._store = store
        self._capacity = capacity
        self._locks = defaultdict(asyncio.Lock)

    async def reserve(self, event, count):
        self._check(count)
        async with self._locks[event]:
            taken = await self._taken(event)
            if taken + count > self._capacity:
                return False
            await self._store.set(event, taken + count)
            return True

    async def cancel(self, event, count):
        self._check(count)
        async with self._locks[event]:
            taken = await self._taken(event)
            if count > taken:
                raise ValueError("cannot cancel more seats than are taken")
            await self._store.set(event, taken - count)

    async def _taken(self, event):
        return await self._store.get(event) or 0

    @staticmethod
    def _check(count):
        if count < 1:
            raise ValueError("count must be at least 1")
