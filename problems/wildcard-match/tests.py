"""Deterministic tests for matches. Every test takes the solution module."""
import random


def cases(module, pattern, yes=(), no=()):
    for name in (*yes, *no):
        got = module.matches(pattern, name)
        assert got is (name in yes), f"matches({pattern!r}, {name!r}) = {got}"


def test_without_wildcards(module):
    cases(module, "a.b", ["a.b"], ["a.bc", "xa.b", "aXb", "A.b", ""])
    cases(module, "", [""], ["a"])
    cases(module, "(a+b)$", ["(a+b)$"], ["aab"])


def test_wildcards(module):
    cases(module, "*.py", [".py", "a.py", "a.b.py"], ["a.pyc", "apy"])
    cases(module, "a?c", ["abc", "a?c"], ["ac", "abbc"])
    cases(module, "a*b*c", ["abc", "axbxc", "abcbc"], ["acb"])


def test_wildcards_stop_at_slash(module):
    cases(module, "*", ["", "ab"], ["/", "a/b"])
    cases(module, "a?b", ["a.b"], ["a/b"])


def test_two_stars(module):
    cases(module, "**", ["", "a", "a/b/c"])
    cases(module, "a/**/b", ["a/x/b", "a/x/y/b", "a//b"], ["a/b"])


def test_sets(module):
    cases(module, "[abx-z]", ["a", "b", "x", "y", "z"], ["c", "-", "", "ab"])
    cases(module, "v[0-9][!0-9]", ["v1a", "v0-"], ["v11", "va1", "v1"])


def test_set_with_not_and_slash(module):
    cases(module, "a[!b]c", ["aac"], ["abc", "a/c"])


def test_caret_in_set(module):
    cases(module, "[^a]", ["^", "a"], ["b"])
    cases(module, "[!^a]", ["b"], ["^", "a"])


def test_backslash(module):
    cases(module, r"\*", ["*"], ["a", ""])
    cases(module, r"a\?\\\[", ["a?\\["], ["ab\\["])


def test_line_breaks(module):
    cases(module, "a*", ["a\n", "a\nb"])
    cases(module, "a", ["a"], ["a\n"])


def test_random_patterns(module):
    """Every part of a random pattern comes with a function that says which text it accepts."""
    rng = random.Random(8)
    alphabet = "ab^/*"

    def one(accepts):
        return lambda text: len(text) == 1 and accepts(text)

    parts = [
        ("a", one("a".__eq__)), ("^", one("^".__eq__)), ("/", one("/".__eq__)), (r"\*", one("*".__eq__)),
        ("?", one("/".__ne__)), ("*", lambda text: "/" not in text), ("**", lambda text: True),
        ("[ab]", one(lambda c: c in "ab")), ("[!a]", one(lambda c: c not in "a/")), ("[a-b*]", one(lambda c: c in "ab*")),
        ("[^b]", one(lambda c: c in "^b")), ("[!^b]", one(lambda c: c not in "^b/")),
    ]

    def accepted(chosen, name):
        if not chosen:
            return name == ""
        return any(chosen[0][1](name[:i]) and accepted(chosen[1:], name[i:]) for i in range(len(name) + 1))

    for _ in range(6000):
        chosen = rng.choices(parts, k=rng.randint(1, 4))
        pattern = "".join(text for text, _ in chosen)
        # Stars side by side would be read as another pattern.
        if any(a.startswith("*") and b.startswith("*") for (a, _), (b, _) in zip(chosen, chosen[1:])):
            continue
        name = "".join(rng.choices(alphabet, k=rng.randint(0, 5)))
        got = module.matches(pattern, name)
        assert got is accepted(chosen, name), f"matches({pattern!r}, {name!r}) = {got}"
