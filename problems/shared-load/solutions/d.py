import asyncio


class Loader:
    """Lets all callers that want the same key at the same time share one load.

    `_tasks` holds the running load for every key that is being loaded.
    """

    def __init__(self, load):
        self._load = load
        self._tasks = {}

    async def get(self, key):
        # There is no await between looking for a task and storing a new one, so
        # two callers can never both start a load.
        if key not in self._tasks:
            self._tasks[key] = asyncio.create_task(self._run(key))

        # Without shield(), cancelling this call would also cancel the task,
        # and with it all other callers. An exception of the load passes
        # through shield() and reaches every caller.
        return await asyncio.shield(self._tasks[key])

    async def _run(self, key):
        # This runs in a task of its own, not in the call that started it. So it
        # continues when that caller is cancelled.
        try:
            return await self._load(key)
        finally:
            # The load has ended, with a result or with an exception. Remove the
            # task before it is done, so that whoever asks from now on starts a
            # new load.
            del self._tasks[key]
