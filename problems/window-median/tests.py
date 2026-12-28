"""Deterministic tests for medians. Every test takes the solution module."""
import random


def oracle(values, size):
    """Finds a middle number by counting: enough numbers are not larger, and too few are smaller."""
    def ranked(window, rank):
        return next(x for x in window if sum(y < x for y in window) <= rank < sum(y <= x for y in window))

    result = []
    for i in range(len(values) - size + 1):
        window = values[i:i + size]
        total = ranked(window, (size - 1) // 2) + ranked(window, size // 2)
        result.append((total - total % 2) // 2)
    return result


def check(module, values, size, expected):
    copy = list(values)
    got = module.medians(values, size)
    assert got == expected and all(type(x) is int for x in got), f"medians({copy}, {size}) = {got}, expected {expected}"
    assert values == copy, "the list was changed"


def test_odd_size(module):
    check(module, [5, 1, 4, 2, 3], 3, [4, 2, 3])


def test_even_size(module):
    check(module, [1, 5, 3], 2, [3, 4])


def test_even_size_and_large_steps(module):
    check(module, [3, 1, 9], 2, [2, 5])
    check(module, [1, 3, -7], 2, [2, -2])


def test_size_one(module):
    check(module, [3, -1, 3], 1, [3, -1, 3])


def test_short_lists(module):
    check(module, [], 1, [])
    check(module, [1, 2], 3, [])
    check(module, [4, 2, 9], 3, [4])


def test_equal_numbers(module):
    check(module, [2, 2, 1, 2, 2], 3, [2, 2, 2])


def test_rounds_down(module):
    check(module, [-3, -2], 2, [-3])
    check(module, [0, -1], 2, [-1])


def test_large_numbers(module):
    big = 10**18
    check(module, [big, big - 2], 2, [big - 1])
    check(module, [-big, -big + 2], 2, [-big + 1])


def test_random_lists(module):
    rng = random.Random(9)
    for _ in range(1500):
        values = [rng.randint(-9, 9) for _ in range(rng.randint(0, 9))]
        size = rng.randint(1, 5)
        check(module, values, size, oracle(values, size))
