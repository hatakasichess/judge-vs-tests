"""Deterministic tests for changes. Every test takes the solution module."""
import copy
import random


def check(module, old, new, expected):
    copies = copy.deepcopy((old, new))
    got = module.changes(old, new)
    # repr tells 1, 1.0 and True apart.
    assert repr(got) == repr(expected), f"changes({old}, {new}) = {got}, expected {expected}"
    assert repr((old, new)) == repr(copies), "the input was changed"


def test_no_difference(module):
    check(module, {}, {}, [])
    check(module, {"a": 1, "b": {"c": [1, {}]}}, {"b": {"c": [1, {}]}, "a": 1}, [])


def test_top_level(module):
    check(module, {"a": 1, "b": 2, "c": "x"}, {"b": 3, "c": "x", "d": 4},
          [("remove", ("a",), 1), ("change", ("b",), 2, 3), ("add", ("d",), 4)])


def test_nested(module):
    check(module, {"a": {"x": 1, "y": {"z": 1}}, "b": 1}, {"a": {"y": {"z": 2}, "w": {}}, "b": {"c": 1}}, [
        ("add", ("a", "w"), {}), ("remove", ("a", "x"), 1), ("change", ("a", "y", "z"), 1, 2), ("change", ("b",), 1, {"c": 1}),
    ])


def test_none_is_a_value(module):
    check(module, {"a": None, "b": None}, {"b": 0, "c": None},
          [("remove", ("a",), None), ("change", ("b",), None, 0), ("add", ("c",), None)])


def test_lists_are_whole_values(module):
    check(module, {"a": [1, 2]}, {"a": [2, 1]}, [("change", ("a",), [1, 2], [2, 1])])


def test_types(module):
    check(module, {"a": 1, "b": 1, "c": 0.0}, {"a": True, "b": 1.0, "c": False},
          [("change", ("a",), 1, True), ("change", ("b",), 1, 1.0), ("change", ("c",), 0.0, False)])


def test_types_inside_lists(module):
    check(module, {"a": [1]}, {"a": [True]}, [("change", ("a",), [1], [True])])
    check(module, {"a": [{"b": 0}]}, {"a": [{"b": 0.0}]}, [("change", ("a",), [{"b": 0}], [{"b": 0.0}])])


def flat(value, path=()):
    """Every path of a configuration with its value as text that shows types. Dictionaries only count as being there."""
    if isinstance(value, dict):
        result = {path: "dict"}
        for key, inner in value.items():
            result.update(flat(inner, path + (key,)))
        return result
    return {path: typed(value)}


def typed(value):
    if isinstance(value, dict):
        return "{" + ",".join(f"{key!r}:{typed(value[key])}" for key in sorted(value)) + "}"
    if isinstance(value, list):
        return "[" + ",".join(map(typed, value)) + "]"
    return repr(value)


def at(value, path):
    for key in path:
        value = value[key]
    return value


def oracle(old, new):
    """Compares two flat lists of paths, and leaves out paths below one that is listed already."""
    a, b = flat(old), flat(new)
    result = []
    for path in sorted(a.keys() | b.keys()):
        if any(path[:len(done[1])] == done[1] for done in result) or a.get(path) == b.get(path):
            continue
        if path not in a:
            result.append(("add", path, at(new, path)))
        elif path not in b:
            result.append(("remove", path, at(old, path)))
        else:
            result.append(("change", path, at(old, path), at(new, path)))
    return result


def test_random_configurations(module):
    rng = random.Random(10)

    def value(depth):
        kind = rng.choice(["leaf", "leaf", "list", "dict"]) if depth else "leaf"
        if kind == "leaf":
            return rng.choice([0, 1, 1.0, True, False, None, "a"])
        if kind == "list":
            return [value(depth - 1) for _ in range(rng.randint(0, 2))]
        return config(depth - 1)

    def config(depth):
        keys = rng.sample("abc", rng.randint(0, 3))
        return {key: value(depth) for key in keys}

    for _ in range(3000):
        old, new = config(2), config(2)
        check(module, old, new, oracle(old, new))
