import asyncio


async def run_all(jobs, limit):
    results = [None] * len(jobs)
    waiting = iter(enumerate(jobs))
    failed = False

    async def work():
        nonlocal failed
        for i, job in waiting:
            if failed:
                return
            try:
                results[i] = await job()
            except BaseException:
                failed = True
                raise

    if not jobs:
        return []
    workers = [asyncio.create_task(work()) for _ in range(min(limit, len(jobs)))]
    try:
        done, _ = await asyncio.wait(workers, return_when=asyncio.FIRST_EXCEPTION)
    finally:
        for worker in workers:
            worker.cancel()
        await asyncio.wait(workers)
    for worker in done:
        worker.result()
    return results
