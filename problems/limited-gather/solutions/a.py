import asyncio


async def run_all(jobs, limit):
    d = {}
    r = [None] * len(jobs)
    i = 0
    x = None
    try:
        while True:
            while x is None and i < len(jobs) and len(d) < limit:
                d[asyncio.ensure_future(jobs[i]())] = i
                i = i + 1
            if len(d) == 0:
                break
            a, b = await asyncio.wait(list(d), return_when=asyncio.FIRST_COMPLETED)
            for t in a:
                k = d.pop(t)
                if t.cancelled():
                    pass
                elif t.exception() is not None:
                    if x is None:
                        x = t.exception()
                        for q in b:
                            q.cancel()
                else:
                    r[k] = t.result()
    except asyncio.CancelledError:
        for t in d:
            t.cancel()
        while len(d) > 0:
            a, b = await asyncio.wait(list(d))
            for t in a:
                d.pop(t)
        raise
    if x is not None:
        raise x
    return r
