"""Deterministic tests for split_amount. Every test takes the solution module."""
from fractions import Fraction
from itertools import product


def oracle(total, weights):
    """Slow and literal: exact fractions, one leftover cent at a time."""
    parts = [Fraction(total * w, sum(weights)) for w in weights]
    result = [p.numerator // p.denominator for p in parts]
    waiting = list(range(len(weights)))
    while sum(result) < total:
        best = waiting[0]
        for i in waiting[1:]:
            if parts[i] % 1 > parts[best] % 1:
                best = i
        waiting.remove(best)
        result[best] += 1
    return result


def expect(module, total, weights):
    wanted = oracle(total, weights)
    got = module.split_amount(total, list(weights))
    assert got == wanted, f"split_amount({total}, {list(weights)}) = {got}, expected {wanted}"


def test_example(module):
    assert module.split_amount(100, [1, 1, 1]) == [34, 33, 33]


def test_no_cents_left_over(module):
    assert module.split_amount(100, [1, 1, 2]) == [25, 25, 50]
    assert module.split_amount(0, [3, 4]) == [0, 0]
    assert module.split_amount(7, [5]) == [7]


def test_zero_weight_gets_nothing(module):
    assert module.split_amount(100, [0, 1, 0, 2]) == [0, 33, 0, 67]


def test_largest_remainder_goes_first(module):
    # Exact parts 1.25, 1.25, 7.5: the only spare cent belongs to the last person.
    assert module.split_amount(10, [1, 1, 6]) == [1, 1, 8]


def test_leftovers_go_to_different_people(module):
    # Exact parts 0.4 for each of five people.
    assert module.split_amount(2, [1, 1, 1, 1, 1]) == [1, 1, 0, 0, 0]


def test_equal_remainders_first_in_list(module):
    assert module.split_amount(1, [1, 1]) == [1, 0]
    assert module.split_amount(5, [1, 1, 1, 1]) == [2, 1, 1, 1]


def test_equal_remainders_of_different_parts(module):
    # Different parts, same remainder: 1/3 + 1/3 + 1/3 and so on.
    for total in range(0, 40):
        for weights in ([1, 4, 7], [7, 4, 1], [4, 1, 7, 10], [10, 1, 1]):
            expect(module, total, weights)


def test_all_small_inputs(module):
    for size in (1, 2, 3):
        for weights in product(range(6), repeat=size):
            if sum(weights):
                for total in range(12):
                    expect(module, total, weights)


def test_large_amounts(module):
    for total in (10**18, 10**18 - 1, 10**17 + 3):
        for weights in ([1, 1, 1], [3, 5, 9], [1, 10**6, 7]):
            expect(module, total, weights)


def test_errors(module):
    for weights in ([], [0], [0, 0, 0]):
        try:
            module.split_amount(10, weights)
        except ValueError:
            continue
        raise AssertionError(f"no ValueError for weights {weights}")


def test_input_is_not_changed(module):
    weights = [3, 1, 2]
    module.split_amount(100, weights)
    assert weights == [3, 1, 2]
