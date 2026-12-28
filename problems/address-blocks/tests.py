"""Deterministic tests for blocks. Every test takes the solution module."""
import random
from functools import cache


@cache
def fewest(length_start, end):
    """The smallest number of blocks for the addresses from length_start to end - 1, by trying every first block."""
    if length_start == end:
        return 0
    sizes = [2**k for k in range(7) if length_start % 2**k == 0 and length_start + 2**k <= end]
    return 1 + min(fewest(length_start + size, end) for size in sizes)


def valid(got, first, last):
    """The blocks are allowed, in order, and cover exactly the range."""
    position = first
    for start, size in got:
        assert isinstance(start, int) and isinstance(size, int) and size > 0, f"({first}, {last}): {got}"
        assert start == position and size & (size - 1) == 0 and start % size == 0, f"({first}, {last}): {got}"
        position += size
    assert position == last + 1, f"({first}, {last}): {got}"


def test_example(module):
    assert module.blocks(3, 8) == [(3, 1), (4, 4), (8, 1)]


def test_one_address(module):
    assert module.blocks(0, 0) == [(0, 1)]
    assert module.blocks(7, 7) == [(7, 1)]


def test_from_zero(module):
    assert module.blocks(0, 7) == [(0, 8)]
    assert module.blocks(0, 6) == [(0, 4), (4, 2), (6, 1)]


def test_not_aligned(module):
    assert module.blocks(2, 5) == [(2, 2), (4, 2)]
    assert module.blocks(1, 4) == [(1, 1), (2, 2), (4, 1)]


def test_one_whole_block(module):
    assert module.blocks(16, 31) == [(16, 16)]


def test_large_numbers(module):
    top = 2**64 - 1
    assert module.blocks(0, top) == [(0, 2**64)]
    assert module.blocks(2**63, top) == [(2**63, 2**63)]
    got = module.blocks(1, top - 1)
    valid(got, 1, top - 1)
    assert len(got) == 126
    got = module.blocks(0, top - 1)
    valid(got, 0, top - 1)
    assert len(got) == 64


def test_random_ranges(module):
    rng = random.Random(7)
    for _ in range(3000):
        first = rng.choice([0, rng.randint(0, 60)])
        last = rng.randint(first, 63)
        got = module.blocks(first, last)
        valid(got, first, last)
        assert len(got) == fewest(first, last + 1), f"({first}, {last}): {got} is not the shortest"
