"""Deterministic tests for RangeMap. Every test takes the solution module."""
import random

LOW, HIGH = -2, 14


def oracle_ranges(cells):
    """`cells`: x -> value for a few small numbers. Reads off the ranges one number at a time."""
    result = []
    for x in sorted(cells):
        if result and result[-1][1] == x and result[-1][2] == cells[x]:
            result[-1] = (result[-1][0], x + 1, cells[x])
        else:
            result.append((x, x + 1, cells[x]))
    return result


def content(ranges):
    return [tuple(r) for r in ranges.ranges()]


def test_empty(module):
    ranges = module.RangeMap()
    assert content(ranges) == [] and ranges.get(0) is None
    ranges.clear(1, 5)
    assert content(ranges) == []


def test_set_and_get(module):
    ranges = module.RangeMap()
    ranges.set(2, 5, "a")
    assert [ranges.get(x) for x in range(1, 7)] == [None, "a", "a", "a", None, None]
    assert content(ranges) == [(2, 5, "a")]


def test_replaces_the_overlap(module):
    ranges = module.RangeMap()
    ranges.set(0, 6, "a")
    ranges.set(4, 9, "b")
    assert content(ranges) == [(0, 4, "a"), (4, 9, "b")]
    ranges.clear(0, 2)
    assert content(ranges) == [(2, 4, "a"), (4, 9, "b")]


def test_change_inside_a_range(module):
    ranges = module.RangeMap()
    ranges.set(0, 10, "a")
    ranges.set(3, 5, "b")
    assert content(ranges) == [(0, 3, "a"), (3, 5, "b"), (5, 10, "a")]
    ranges.clear(7, 8)
    assert content(ranges) == [(0, 3, "a"), (3, 5, "b"), (5, 7, "a"), (8, 10, "a")]
    assert ranges.get(9) == "a"


def test_joins_on_one_side(module):
    ranges = module.RangeMap()
    ranges.set(0, 3, "a")
    ranges.set(3, 5, "a")
    assert content(ranges) == [(0, 5, "a")]
    ranges.set(-4, 0, "a")
    assert content(ranges) == [(-4, 5, "a")]


def test_joins_on_both_sides(module):
    ranges = module.RangeMap()
    ranges.set(0, 3, "a")
    ranges.set(5, 8, "a")
    ranges.set(3, 5, "a")
    assert content(ranges) == [(0, 8, "a")]


def test_values_that_count_as_false(module):
    ranges = module.RangeMap()
    ranges.set(0, 3, 0)
    ranges.set(5, 6, "")
    assert ranges.get(1) == 0 and ranges.get(5) == ""
    assert content(ranges) == [(0, 3, 0), (5, 6, "")]


def test_large_numbers(module):
    ranges = module.RangeMap()
    ranges.set(-10**12, 10**12, "a")
    assert content(ranges) == [(-10**12, 10**12, "a")]
    assert ranges.get(10**12) is None and ranges.get(-10**12) == "a"


def test_random_changes(module):
    rng = random.Random(1)
    for _ in range(400):
        ranges, cells, steps = module.RangeMap(), {}, []
        for _ in range(rng.randint(1, 8)):
            start = rng.randint(LOW, HIGH - 1)
            end = rng.randint(start + 1, HIGH)
            value = rng.choice(["a", "b", None])
            steps.append((start, end, value))
            if value is None:
                ranges.clear(start, end)
                for x in range(start, end):
                    cells.pop(x, None)
            else:
                ranges.set(start, end, value)
                cells.update(dict.fromkeys(range(start, end), value))
            assert content(ranges) == oracle_ranges(cells), f"after {steps}: {content(ranges)}"
            for x in range(LOW - 1, HIGH + 1):
                assert ranges.get(x) == cells.get(x), f"after {steps}: get({x})"
