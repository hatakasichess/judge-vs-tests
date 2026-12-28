# Cache with a time limit

Write a class `Cache` that keeps a limited number of values for a limited time. The caller passes the time `now` to every
call, as a whole number. From call to call it stays the same or grows.

- `Cache(capacity, ttl)`: both are 1 or more.
- `put(key, value, now)` stores a value. If the key is already there, the value is replaced.
- `get(key, now)` returns the value, or `None` if there is none. `None` is never stored as a value.

Rules:

1. An entry lives while `now < t + ttl`, where `t` is the time of the last `put` for its key. After that it is gone, as if it
   had never been stored. `get` does not make an entry live longer.
2. An entry is *used* when it is stored, replaced, or found by `get`.
3. The cache never holds more than `capacity` living entries. If a `put` with a new key would exceed that, the living entry
   whose last use was longest ago is removed first. No other entry is ever removed before its time.
