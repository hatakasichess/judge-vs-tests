class Loader:
    def __init__(self, load):
        self._load = load
        self._results = {}

    async def get(self, key):
        if key not in self._results:
            self._results[key] = await self._load(key)
        return self._results[key]
