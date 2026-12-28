import asyncio


class SeatPool:
    def __init__(self, store, capacity):
        self.s = store
        self.c = capacity
        self.d = {}

    async def reserve(self, event, count):
        return await self.x(event, count, 1)

    async def cancel(self, event, count):
        await self.x(event, count, 2)

    async def x(self, e, n, m):
        if n < 1:
            raise ValueError
        if e in self.d:
            pass
        else:
            self.d[e] = []
        q = self.d[e]
        f = asyncio.get_running_loop().create_future()
        q.append(f)
        if len(q) > 1:
            await q[len(q) - 2]
        try:
            v = await self.s.get(e)
            if v == None:
                v = 0
            if m == 1:
                if v + n > self.c:
                    return False
                else:
                    await self.s.set(e, v + n)
                    return True
            else:
                if v - n < 0:
                    raise ValueError
                await self.s.set(e, v - n)
        finally:
            f.set_result(None)
            q.remove(f)
