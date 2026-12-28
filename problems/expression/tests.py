"""Deterministic tests for evaluate. Every test takes the solution module."""
import random


def cases(module, expected):
    for text, wanted in expected.items():
        got = module.evaluate(text)
        assert got == wanted and isinstance(got, int), f"evaluate({text!r}) = {got!r}, expected {wanted}"


def raises(error, module, text):
    try:
        got = module.evaluate(text)
    except error:
        return
    raise AssertionError(f"evaluate({text!r}) = {got!r}, expected {error.__name__}")


def test_simple(module):
    cases(module, {"7": 7, "1+2*3": 7, "(1+2)*3": 9, " 10 - 4 - 3 ": 3, "100/5/2": 10, "2*(3+(4-1))": 12, "2+-3": -1})


def test_power_from_right_to_left(module):
    cases(module, {"2^3^2": 512, "(2^3)^2": 64, "2*3^2": 18, "2^0": 1, "0^0": 1})


def test_signs(module):
    cases(module, {"-3": -3, "--5": 5, "2*-3": -6, "-(1 + 2)": -3, "4 - -1": 5, "2^--3": 8, "- - - 1": -1})


def test_sign_is_weaker_than_power(module):
    cases(module, {"-2^2": -4, "(-2)^2": 4, "3-2^2": -1, "2*-2^2": -8, "--2^2": 4})


def test_division_rounds_toward_zero(module):
    cases(module, {"7/2": 3, "-7/2": -3, "7/-2": -3, "-7/-2": 3, "(0-7)/2": -3, "-1/2": 0})


def test_large_numbers(module):
    big = 10**30 + 7
    cases(module, {f"{big}/1": big, f"-{big}/3": -(big // 3), f"{big}*{big}/{big}": big, f"{2**53 + 1}/1": 2**53 + 1})


def test_leading_zeros(module):
    cases(module, {"007+1": 8, "0010": 10})


def test_division_by_zero(module):
    raises(ZeroDivisionError, module, "1/0")
    raises(ZeroDivisionError, module, "5/(3-3)")


def test_negative_exponent(module):
    raises(ValueError, module, "2^-1")
    raises(ValueError, module, "1^-1")


def build(rng, depth):
    """A random tree with its value and its text. The text has only the parentheses that the rules need."""
    # Strength of the text: 1 sum, 2 product, 3 sign, 4 power, 5 value.
    kind = rng.choice(["number", "+", "-", "*", "/", "^", "sign"]) if depth else "number"
    if kind == "number":
        number = rng.randint(0, 9)
        return number, str(number), 5

    def part(weakest):
        value, text, strength = build(rng, depth - 1)
        return value, text if strength >= weakest else f"({text})"

    if kind == "sign":
        value, text = part(3)
        return -value, f"-{text}", 3
    if kind == "^":
        base, left = part(5)
        exponent, right = part(3)
        if not 0 <= exponent <= 4 or abs(base) > 10**6:
            return build(rng, depth - 1)
        return base**exponent, f"{left}^{right}", 4
    level = 1 if kind in "+-" else 2
    a, left = part(level)
    b, right = part(level + 1)
    if kind == "/":
        if b == 0:
            return build(rng, depth - 1)
        quotient = abs(a) // abs(b)
        return quotient if (a < 0) == (b < 0) else -quotient, f"{left}/{right}", level
    return {"+": a + b, "-": a - b, "*": a * b}[kind], f"{left} {kind} {right}", level


def test_random_expressions(module):
    rng = random.Random(3)
    for _ in range(3000):
        value, text, _ = build(rng, 4)
        if abs(value) < 10**15:
            cases(module, {text: value})
