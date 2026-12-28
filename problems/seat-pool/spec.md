# Seat pool

Write a class `SeatPool` that reserves seats for events. It runs in one `asyncio` event loop, where many coroutines
use the same `SeatPool` object at the same time.

The numbers are kept in a store that is passed in. The store has two coroutines and nothing else:

- `await store.get(event)` returns the number of seats taken, or `None` if nothing was stored for this event yet.
- `await store.set(event, taken)` saves the number of seats taken.

Both can take any amount of time, and other coroutines run while they wait. Both can raise an exception; nothing is saved
then. Only this one `SeatPool` object uses the store.

The class:

- `SeatPool(store, capacity)`: every event has `capacity` seats.
- `await pool.reserve(event, count)`: takes `count` seats and returns `True` if at least that many are free. Otherwise it
  returns `False` and changes nothing.
- `await pool.cancel(event, count)`: gives `count` seats back. If fewer than `count` seats are taken, it raises
  `ValueError` and changes nothing.
- Both raise `ValueError` if `count` is less than 1.

Rules:

- However the calls overlap in time, the result must be the same as if calls for one event had run one after another in
  some order. No seat is sold twice, and no change is lost.
- Calls for one event must not wait for calls for another event.
- If the store raises an exception, the caller gets it, and later calls work normally.

Coroutines are not cancelled from outside.
