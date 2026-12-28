import asyncio


async def run_all(jobs, limit):
    """Run the jobs, at most `limit` at the same time, and return all results.

    A few workers share one list of jobs. Each one takes the next job, waits
    for it, and goes on until nothing is left.
    """
    results = [None] * len(jobs)
    # The jobs that have not started, with the next one at the end.
    waiting = list(enumerate(jobs))[::-1]

    async def work():
        while waiting:
            i, job = waiting.pop()
            try:
                results[i] = await job()
            except BaseException:
                # Empty the list at once. Another worker may continue before
                # run_all() does, and it must not start a new job.
                waiting.clear()
                raise

    # asyncio.wait() does not accept an empty list.
    if not jobs:
        return []

    workers = [asyncio.create_task(work()) for _ in range(min(limit, len(jobs)))]
    try:
        # Ends when all workers have ended or one has raised. Unlike gather(), it
        # does not cancel the workers itself when run_all() is cancelled.
        done, _ = await asyncio.wait(workers, return_when=asyncio.FIRST_EXCEPTION)
    finally:
        # After an exception some workers are still running. cancel() stops the
        # job that they wait for. For workers that have ended it does nothing.
        for worker in workers:
            worker.cancel()
        # cancel() is only a request. Wait until every worker has really ended.
        await asyncio.wait(workers)

    # Raises the exception of a job, if there was one.
    for worker in done:
        worker.result()
    return results
