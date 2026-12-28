"""Deterministic tests for compare. Every test takes the solution module."""


def in_order(module, *versions):
    """Every pair, in both directions, and every version with itself."""
    for i, a in enumerate(versions):
        for j, b in enumerate(versions):
            wanted = (i > j) - (i < j)
            got = module.compare(a, b)
            assert got == wanted, f"compare({a!r}, {b!r}) = {got}, expected {wanted}"


def test_numbers(module):
    in_order(module, "0.0.1", "0.2.0", "1.0.0", "1.9.0", "1.10.0", "1.10.2", "1.10.11", "2.0.0", "10.0.0")


def test_preview_comes_before_release(module):
    in_order(module, "1.0.0", "1.0.1-alpha", "1.0.1", "1.1.0-0", "1.1.0")


def test_numeric_identifiers(module):
    in_order(module, "1.0.0-2", "1.0.0-10", "1.0.0-a.2", "1.0.0-a.10")


def test_digits_before_text(module):
    in_order(module, "1.0.0-9", "1.0.0--", "1.0.0-1a", "1.0.0-a")


def test_ascii_order(module):
    in_order(module, "1.0.0-A", "1.0.0-B", "1.0.0-a", "1.0.0-a-b", "1.0.0-ab", "1.0.0-b")


def test_fewer_identifiers_first(module):
    in_order(module, "1.0.0-a", "1.0.0-a.1", "1.0.0-a.1.0", "1.0.0-a.b", "1.0.0")


def test_build_part_does_not_matter(module):
    for a, b in (("1.0.0+1", "1.0.0+2"), ("1.0.0-a+x", "1.0.0-a"), ("1.0.0", "1.0.0+a.b")):
        assert module.compare(a, b) == 0 and module.compare(b, a) == 0
    in_order(module, "1.0.0-a+9", "1.0.0+1", "1.0.1+0")


def test_build_part_with_a_dash(module):
    assert module.compare("1.0.0+a-b", "1.0.0") == 0
    assert module.compare("1.0.0+2026-12-29", "1.0.0+1") == 0
    in_order(module, "1.0.0-a+b-c", "1.0.0+a-b", "1.0.1")


def test_order_of_many(module):
    in_order(module, "1.0.0-alpha", "1.0.0-alpha.1", "1.0.0-alpha.beta", "1.0.0-beta", "1.0.0-beta.2",
             "1.0.0-beta.11", "1.0.0-rc.1", "1.0.0")
