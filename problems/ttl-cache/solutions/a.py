from collections import OrderedDict


class Cache:
    def __init__(self, capacity, ttl):
        self._capacity = capacity
        self._ttl = ttl
        self._entries = OrderedDict()

    def put(self, key, value, now):
        self._entries.pop(key, None)
        if len(self._entries) >= self._capacity:
            self._entries.popitem(last=False)
        self._entries[key] = (value, now + self._ttl)

    def get(self, key, now):
        if key not in self._entries:
            return None
        value, end = self._entries[key]
        if now >= end:
            del self._entries[key]
            return None
        self._entries.move_to_end(key)
        return value
