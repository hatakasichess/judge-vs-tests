from collections import OrderedDict


class Cache:
    """A cache with a limited size and a limited life for every entry.

    `_entries` maps a key to (value, end of life). Its order is the order of
    use: the entry whose last use was longest ago comes first.
    """

    def __init__(self, capacity, ttl):
        self._capacity = capacity
        self._ttl = ttl
        self._entries = OrderedDict()

    def put(self, key, value, now):
        # Entries whose time is over must not take up space, or a living entry
        # could be removed although there is room.
        self._drop_expired(now)

        # The key itself does not count either: replacing a value needs no
        # extra space. Removing it here also puts it at the end of the order.
        self._entries.pop(key, None)

        # Expired entries are gone, so the first one is the living entry whose
        # last use was longest ago.
        if len(self._entries) == self._capacity:
            self._entries.popitem(last=False)

        self._entries[key] = (value, now + self._ttl)

    def get(self, key, now):
        self._drop_expired(now)
        if key not in self._entries:
            return None

        # Being found counts as a use, but the end of life stays the same.
        self._entries.move_to_end(key)
        return self._entries[key][0]

    def _drop_expired(self, now):
        # The order of use says nothing about the end of life, because get()
        # changes only the first. So every entry has to be checked.
        expired = [key for key, (_, end) in self._entries.items() if now >= end]
        for key in expired:
            del self._entries[key]
