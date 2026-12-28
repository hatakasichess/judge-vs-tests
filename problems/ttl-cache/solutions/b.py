class Cache:
    def __init__(self, capacity, ttl):
        self._capacity = capacity
        self._ttl = ttl
        self._entries = {}

    def put(self, key, value, now):
        if key not in self._entries and len(self._entries) >= self._capacity:
            oldest = min(self._entries, key=lambda k: self._entries[k][1])
            del self._entries[oldest]
        self._entries[key] = (value, now)

    def get(self, key, now):
        if key not in self._entries:
            return None
        value, stored = self._entries[key]
        if now - stored > self._ttl:
            del self._entries[key]
            return None
        return value
