"""Deterministic tests for Store. Every test takes the solution module."""
import random


def content(store, keys="abc"):
    return {key: store.get(key) for key in keys if store.get(key) is not None}


def raises(call):
    try:
        call()
    except RuntimeError:
        return True
    return False


def test_without_transactions(module):
    store = module.Store()
    store.set("a", 1)
    store.set("b", 1)
    store.set("a", 2)
    store.delete("c")
    assert content(store) == {"a": 2, "b": 1}
    assert (store.count(1), store.count(2), store.count(3)) == (1, 1, 0)
    store.delete("b")
    assert content(store) == {"a": 2} and store.count(1) == 0


def test_rollback(module):
    store = module.Store()
    store.set("a", 1)
    store.set("b", 0)
    store.begin()
    store.set("a", 2)
    store.set("a", 3)
    store.delete("b")
    store.set("c", 3)
    assert content(store) == {"a": 3, "c": 3} and store.count(3) == 2
    store.rollback()
    assert content(store) == {"a": 1, "b": 0} and store.count(3) == 0


def test_commit(module):
    store = module.Store()
    store.set("a", 1)
    store.begin()
    store.delete("a")
    store.set("b", 2)
    store.commit()
    assert content(store) == {"b": 2} and store.count(1) == 0


def test_inner_rollback(module):
    store = module.Store()
    store.begin()
    store.set("a", 1)
    store.begin()
    store.set("a", 2)
    store.rollback()
    assert content(store) == {"a": 1}
    store.commit()
    assert content(store) == {"a": 1}


def test_outer_rollback_after_inner_commit(module):
    store = module.Store()
    store.set("a", 1)
    store.begin()
    store.begin()
    store.set("a", 2)
    store.commit()
    assert content(store) == {"a": 2}
    store.rollback()
    assert content(store) == {"a": 1}


def test_outer_rollback_of_a_key_changed_twice(module):
    store = module.Store()
    store.set("a", 1)
    store.begin()
    store.set("a", 2)
    store.begin()
    store.set("a", 3)
    store.commit()
    store.rollback()
    assert content(store) == {"a": 1}


def test_inner_delete_is_kept(module):
    store = module.Store()
    store.set("a", 1)
    store.begin()
    store.begin()
    store.delete("a")
    store.commit()
    assert content(store) == {} and store.count(1) == 0
    store.commit()
    assert content(store) == {} and store.count(1) == 0


def test_nothing_open(module):
    store = module.Store()
    assert raises(store.commit) and raises(store.rollback)
    store.begin()
    store.commit()
    assert raises(store.commit) and raises(store.rollback)


def test_random_calls(module):
    rng = random.Random(4)
    for _ in range(500):
        # The oracle keeps a full copy of the content for every open transaction.
        store, data, copies, steps = module.Store(), {}, [], []
        for _ in range(20):
            call = rng.choice(["set", "set", "set", "delete", "begin", "begin", "commit", "rollback"])
            key, value = rng.choice("abc"), rng.randint(0, 2)
            steps.append((call, key, value))
            if call == "set":
                store.set(key, value)
                data[key] = value
            elif call == "delete":
                store.delete(key)
                data.pop(key, None)
            elif call == "begin":
                store.begin()
                copies.append(dict(data))
            elif not copies:
                assert raises(getattr(store, call)), f"{steps}: no RuntimeError"
            elif call == "commit":
                store.commit()
                copies.pop()
            else:
                store.rollback()
                data = copies.pop()
            assert content(store) == data, f"after {steps}: {content(store)}, expected {data}"
            for number in range(3):
                wanted = sum(v == number for v in data.values())
                assert store.count(number) == wanted, f"after {steps}: count({number}), expected {wanted}"
