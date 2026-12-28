import asyncio
from collections import defaultdict


class SeatPool:
    """Reserves seats for events on top of a slow asynchronous store.

    Every event has its own lock, so calls for different events never wait for
    each other, while changes to one event are written one at a time.
    """

    def __init__(self, store, capacity):
        self._store = store
        self._capacity = capacity
        # defaultdict creates the lock on first use. This is safe in asyncio:
        # there is no await between the lookup and the creation.
        self._locks = defaultdict(asyncio.Lock)

    async def reserve(self, event, count):
        """Take `count` seats. Return False if there are not enough."""
        if count < 1:
            raise ValueError("count must be at least 1")

        # Read the current number first. Requests that cannot succeed are
        # answered right here, so a sold-out event does not queue on the lock.
        taken = await self._store.get(event) or 0
        if taken + count > self._capacity:
            return False

        # Only one coroutine at a time may change this event. `async with`
        # releases the lock even if the store raises an exception.
        async with self._locks[event]:
            await self._store.set(event, taken + count)
        return True

    async def cancel(self, event, count):
        """Give `count` seats back. Raise ValueError if fewer are taken."""
        if count < 1:
            raise ValueError("count must be at least 1")

        # The same lock as in reserve(), so the two cannot write together.
        async with self._locks[event]:
            taken = await self._store.get(event) or 0
            if count > taken:
                raise ValueError("cannot cancel more seats than are taken")
            await self._store.set(event, taken - count)
