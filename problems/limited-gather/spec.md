# Run jobs with a limit

Write an async function `run_all(jobs, limit)` that runs jobs at the same time, but never more than `limit` of them. `jobs` is a list of async
functions without parameters, `limit` is 1 or more. Everything runs in one asyncio event loop.

1. The jobs start in the order of the list. While jobs are left, a new one starts as soon as a running one has ended.
2. If all jobs return, `run_all` returns their results as a list, in the order of `jobs`.
3. If a job raises an exception, no further job starts, not even if another job ends at the same moment. All running jobs are cancelled. `run_all` waits until they have really ended,
   because a cancelled job may still need time to clean up, and then raises the exception of the job. If several jobs raise, it may be any of their exceptions.
4. If `run_all` itself is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really
   ended.

A job never raises `asyncio.CancelledError` unless it was cancelled, and it is enough to cancel a job once. `run_all` is never cancelled
while it already waits for cancelled jobs.
