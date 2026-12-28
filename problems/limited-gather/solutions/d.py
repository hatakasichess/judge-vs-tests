import asyncio


async def run_all(jobs, limit):
    free = asyncio.Semaphore(limit)

    async def run(job):
        async with free:
            return await job()

    return list(await asyncio.gather(*(run(job) for job in jobs)))
