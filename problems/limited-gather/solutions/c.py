import asyncio


async def run_all(jobs, limit):
    results = [None] * len(jobs)
    waiting = iter(enumerate(jobs))

    async def work():
        for i, job in waiting:
            results[i] = await job()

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
