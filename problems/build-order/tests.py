"""Deterministic tests for order. Every test takes the solution module."""
import copy
import random
from itertools import permutations


def oracle(tasks):
    """The alphabetically first of all allowed orders. Taking the first possible task at every place gives exactly this one."""
    names = sorted(set(tasks) | {name for before in tasks.values() for name in before})
    for candidate in permutations(names):
        place = {name: i for i, name in enumerate(candidate)}
        if all(place[other] < place[name] for name, before in tasks.items() for other in before):
            return list(candidate)
    return None


def check(module, tasks, expected):
    original = copy.deepcopy(tasks)
    try:
        got = module.order(tasks)
    except ValueError:
        got = None
    assert got == expected, f"order({original}) = {got}, expected {expected}"
    assert tasks == original, "the input was changed"


def test_no_tasks(module):
    check(module, {}, [])


def test_chain(module):
    check(module, {"a": ["b"], "b": ["c"], "c": []}, ["c", "b", "a"])


def test_nothing_to_wait_for(module):
    check(module, {"b": [], "c": [], "a": []}, ["a", "b", "c"])


def test_always_the_first_possible_task(module):
    check(module, {"a": ["b"], "b": [], "c": []}, ["b", "a", "c"])
    check(module, {"a": ["z"], "b": [], "z": []}, ["b", "z", "a"])


def test_named_twice(module):
    check(module, {"a": ["b", "b"], "b": []}, ["b", "a"])


def test_named_only_in_a_list(module):
    check(module, {"a": ["b"]}, ["b", "a"])


def test_circles(module):
    check(module, {"a": ["b"], "b": ["a"], "c": []}, None)
    check(module, {"a": ["a"]}, None)


def test_random_tasks(module):
    rng = random.Random(11)
    for _ in range(1500):
        names = rng.sample("abcde", rng.randint(1, 5))
        tasks = {name: rng.choices(names, k=rng.choice([0, 0, 1, 1, 2])) for name in names if rng.random() < 0.9}
        check(module, tasks, oracle(tasks))
