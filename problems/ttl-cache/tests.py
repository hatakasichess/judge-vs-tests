"""Deterministic tests for Cache. Every test takes the solution module."""
import random


class Oracle:
    """Slow and literal: a list of all entries with the number of the call that used them last."""

    def __init__(self, capacity, ttl):
        self.capacity, self.ttl = capacity, ttl
        self.entries, self.calls = [], 0

    def living(self, now):
        return [e for e in self.entries if now < e["stored"] + self.ttl]

    def put(self, key, value, now):
        self.calls += 1
        others = [e for e in self.living(now) if e["key"] != key]
        is_new = len(others) == len(self.living(now))
        if is_new and len(others) + 1 > self.capacity:
            others.remove(min(others, key=lambda e: e["used"]))
        self.entries = others + [{"key": key, "value": value, "stored": now, "used": self.calls}]

    def get(self, key, now):
        self.calls += 1
        for entry in self.living(now):
            if entry["key"] == key:
                entry["used"] = self.calls
                return entry["value"]
        return None


def test_put_and_get(module):
    cache = module.Cache(2, 10)
    assert cache.get("a", 0) is None
    cache.put("a", 1, 0)
    cache.put("b", 0, 0)
    assert (cache.get("a", 1), cache.get("b", 1)) == (1, 0)
    cache.put("a", 3, 2)
    assert cache.get("a", 3) == 3


def test_life_ends_exactly(module):
    cache = module.Cache(2, 10)
    cache.put("a", 1, 5)
    assert cache.get("a", 14) == 1
    assert cache.get("a", 15) is None


def test_get_does_not_prolong_life(module):
    cache = module.Cache(2, 10)
    cache.put("a", 1, 0)
    assert cache.get("a", 9) == 1
    assert cache.get("a", 12) is None


def test_put_starts_a_new_life(module):
    cache = module.Cache(2, 10)
    cache.put("a", 1, 0)
    cache.put("a", 2, 8)
    assert cache.get("a", 17) == 2


def test_get_counts_as_use(module):
    cache = module.Cache(2, 100)
    cache.put("a", 1, 0)
    cache.put("b", 2, 1)
    assert cache.get("a", 2) == 1
    cache.put("c", 3, 3)
    assert (cache.get("a", 4), cache.get("b", 4), cache.get("c", 4)) == (1, None, 3)


def test_replacing_counts_as_use(module):
    cache = module.Cache(2, 100)
    cache.put("a", 1, 0)
    cache.put("b", 2, 1)
    cache.put("a", 9, 2)
    cache.put("c", 3, 3)
    assert (cache.get("a", 4), cache.get("b", 4), cache.get("c", 4)) == (9, None, 3)


def test_replacing_needs_no_space(module):
    cache = module.Cache(2, 100)
    cache.put("a", 1, 0)
    cache.put("b", 2, 1)
    cache.put("b", 3, 2)
    assert (cache.get("a", 3), cache.get("b", 3)) == (1, 3)


def test_expired_entries_take_no_space(module):
    cache = module.Cache(2, 10)
    cache.put("a", 1, 0)
    cache.put("b", 2, 5)
    assert cache.get("a", 6) == 1
    # At 11 "a" is gone, although it was used after "b". So there is room for "c".
    cache.put("c", 3, 11)
    assert (cache.get("a", 12), cache.get("b", 12), cache.get("c", 12)) == (None, 2, 3)


def test_random_calls(module):
    rng = random.Random(2)
    for _ in range(600):
        capacity, ttl = rng.randint(1, 3), rng.randint(1, 8)
        cache, oracle, now, steps = module.Cache(capacity, ttl), Oracle(capacity, ttl), 0, []
        for number in range(25):
            now += rng.choice([0, 1, 1, 2])
            key = rng.choice("abcd")
            if rng.random() < 0.5:
                steps.append(("put", key, number, now))
                cache.put(key, number, now)
                oracle.put(key, number, now)
            else:
                steps.append(("get", key, now))
                got, wanted = cache.get(key, now), oracle.get(key, now)
                assert got == wanted, f"capacity {capacity}, ttl {ttl}, {steps}: got {got}, expected {wanted}"
