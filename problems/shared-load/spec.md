# Shared loading

`load(key)` is a slow async function. Write a class `Loader` that keeps several callers from loading the same key at the same
time.

- `Loader(load)` takes the function.
- `await loader.get(key)` returns the result of `load(key)`.

Rules (everything runs in one asyncio event loop):

1. While a load for a key is running, further calls of `get` for this key do not start another one. They wait for the running
   load and return its result.
2. Nothing is kept. Once a load has ended, with a result or with an exception, the next `get` for this key starts a new one.
3. If the load raises an exception, every call of `get` that waits for it raises that exception.
4. A call of `get` can be cancelled at any time, and then it raises `asyncio.CancelledError` as usual. This never cancels the
   load and never disturbs other callers. The load runs to its end even if nobody waits any more, and rule 1 still holds for it.
5. Loads for different keys do not wait for each other.

`load` itself never raises `asyncio.CancelledError`.
