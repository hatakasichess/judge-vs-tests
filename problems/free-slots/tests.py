"""Deterministic tests for free_slots. Every test takes the solution module."""
from itertools import combinations_with_replacement, product


def oracle(day_start, day_end, bookings, min_length):
    """Slow and literal: mark every occupied minute, then read off the gaps."""
    occupied = set()
    for start, end in bookings:
        occupied.update(range(start, end))
    line = "".join("x" if m in occupied else "." for m in range(day_start, day_end))
    slots = []
    position = day_start
    for piece in line.split("x"):
        if len(piece) >= min_length:
            slots.append((position, position + len(piece)))
        position += len(piece) + 1
    return slots


def call(module, *args):
    return [tuple(slot) for slot in module.free_slots(*args)]


def expect(module, day_start, day_end, bookings, min_length):
    wanted = oracle(day_start, day_end, bookings, min_length)
    got = call(module, day_start, day_end, list(bookings), min_length)
    assert got == wanted, (
        f"free_slots({day_start}, {day_end}, {list(bookings)}, {min_length}) = {got}, expected {wanted}"
    )


def test_example(module):
    assert call(module, 540, 1020, [(600, 660), (720, 780)], 60) == [(540, 600), (660, 720), (780, 1020)]


def test_empty_and_full_day(module):
    assert call(module, 0, 100, [], 1) == [(0, 100)]
    assert call(module, 0, 100, [], 101) == []
    assert call(module, 0, 100, [(0, 100)], 1) == []


def test_minimum_length(module):
    assert call(module, 0, 100, [(30, 71)], 30) == [(0, 30)]


def test_any_order(module):
    assert call(module, 0, 100, [(60, 70), (20, 30)], 1) == [(0, 20), (30, 60), (70, 100)]


def test_overlapping_and_nested(module):
    assert call(module, 0, 100, [(10, 50), (20, 30), (40, 60)], 1) == [(0, 10), (60, 100)]


def test_bookings_across_the_edges(module):
    assert call(module, 100, 200, [(50, 120), (180, 250)], 1) == [(120, 180)]


def test_bookings_before_the_day(module):
    assert call(module, 100, 200, [(20, 50), (60, 100)], 1) == [(100, 200)]


def test_bookings_after_the_day(module):
    assert call(module, 100, 200, [(120, 130), (230, 250)], 1) == [(100, 120), (130, 200)]
    assert call(module, 100, 200, [(200, 250)], 1) == [(100, 200)]


def test_zero_length_bookings(module):
    assert call(module, 0, 100, [(50, 50)], 1) == [(0, 100)]
    assert call(module, 0, 100, [(50, 50)], 60) == [(0, 100)]


def test_all_small_inputs_with_real_bookings_inside_the_day(module):
    # Day 0 to 5, up to three bookings of at least one minute, none beyond the day.
    pairs = [(s, e) for s, e in product(range(6), repeat=2) if s < e]
    for count in range(4):
        for bookings in combinations_with_replacement(pairs, count):
            for min_length in (1, 2):
                expect(module, 0, 5, bookings, min_length)
                expect(module, 0, 5, bookings[::-1], min_length)


def test_all_small_inputs(module):
    # Day 2 to 5, two bookings anywhere from 0 to 7, zero length included.
    pairs = [(s, e) for s, e in product(range(8), repeat=2) if s <= e]
    for bookings in product(pairs, repeat=2):
        for min_length in (1, 2):
            expect(module, 2, 5, bookings, min_length)


def test_input_is_not_changed(module):
    bookings = [(60, 70), (20, 30)]
    module.free_slots(0, 100, bookings, 1)
    assert bookings == [(60, 70), (20, 30)]
