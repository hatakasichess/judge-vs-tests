import asyncio


class Loader:
    def __init__(self, load):
        self.l = load
        self.d = {}
        self.t = []

    async def x(self, k):
        r = None
        e = None
        try:
            r = await self.l(k)
        except Exception as z:
            e = z
        w = self.d[k]
        del self.d[k]
        for f in w:
            if f.done() == False:
                if e is not None:
                    f.set_exception(e)
                else:
                    f.set_result(r)
        self.t = [q for q in self.t if q is not asyncio.current_task()]

    async def get(self, key):
        f = asyncio.get_running_loop().create_future()
        if key in self.d:
            self.d[key] = self.d[key] + [f]
        else:
            self.d[key] = [f]
            self.t = self.t + [asyncio.create_task(self.x(key))]
        return await f
