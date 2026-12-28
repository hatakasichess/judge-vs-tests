from collections import OrderedDict


class Cache:
    def __init__(self, capacity, ttl):
        self._capacity = capacity
        self._ttl = ttl
        self._entries = OrderedDict()

    def put(self, key, value, now):
        self._drop_expired(now)
        if key not in self._entries and len(self._entries) >= self._capacity:
            self._entries.popitem(last=False)
        self._entries[key] = (value, now + self._ttl)
        self._entries.move_to_end(key)

    def get(self, key, now):
        self._drop_expired(now)
        if key not in self._entries:
            return None
        self._entries.move_to_end(key)
        return self._entries[key][0]

    def _drop_expired(self, now):
        for key in [k for k, (_, end) in self._entries.items() if now >= end]:
            del self._entries[key]
