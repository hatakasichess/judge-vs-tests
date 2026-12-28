"""Deterministic tests for wrap. Every test takes the solution module."""
import random
import re


def check(module, text, width, expected):
    got = module.wrap(text, width)
    assert got == expected, f"wrap({text!r}, {width}) = {got}, expected {expected}"


def oracle(text, width):
    """First cuts the text into lines with a regular expression, then stretches by adding one space at a time."""
    pieces = []  # (text, starts a new line, is a full piece of a long word)
    for word in re.findall(r"\S+", text):
        cut = re.findall(f".{{1,{width}}}", word)
        for i, piece in enumerate(cut):
            pieces.append((piece, len(cut) > 1, i < len(cut) - 1))
    lines, closed = [], True
    for piece, new, full in pieces:
        if closed or new or len(lines[-1] + " " + piece) > width:
            lines.append(piece)
        else:
            lines[-1] += " " + piece
        closed = full
    for i, line in enumerate(lines[:-1]):
        gaps = [" "] * line.count(" ")
        k = 0
        while gaps and len(line) - line.count(" ") + sum(map(len, gaps)) < width:
            gaps[k % len(gaps)] += " "
            k += 1
        words = line.split(" ")
        lines[i] = "".join(word + gap for word, gap in zip(words, [*gaps, ""]))
    return lines


def test_no_words(module):
    check(module, "", 5, [])
    check(module, " \n ", 5, [])


def test_one_line(module):
    check(module, "a  b\n c", 9, ["a b c"])
    check(module, "ab cd", 5, ["ab cd"])


def test_lines_are_stretched(module):
    check(module, "aa bb cc", 7, ["aa   bb", "cc"])
    check(module, "a b c dd", 7, ["a  b  c", "dd"])


def test_spaces_are_spread(module):
    check(module, "a b c dddd", 6, ["a  b c", "dddd"])
    check(module, "a b c d eeeeeeee", 9, ["a  b  c d", "eeeeeeee"])


def test_one_word_is_not_stretched(module):
    check(module, "aaaa bbbb cc", 5, ["aaaa", "bbbb", "cc"])


def test_word_as_long_as_the_line(module):
    check(module, "abc d abc", 3, ["abc", "d", "abc"])


def test_long_word_first(module):
    check(module, "abcdefgh i", 3, ["abc", "def", "gh", "i"])
    check(module, "abcd e", 3, ["abc", "d e"])


def test_long_word_after_others(module):
    check(module, "x abcdef", 5, ["x", "abcde", "f"])
    check(module, "x abcdef y", 3, ["x", "abc", "def", "y"])


def test_hyphens(module):
    check(module, "aa bb-cc", 6, ["aa", "bb-cc"])


def test_random_texts(module):
    rng = random.Random(12)
    for _ in range(3000):
        words = ["".join(rng.choices("ab-", k=rng.choice([1, 1, 2, 2, 3, 4, 7]))) for _ in range(rng.randint(0, 8))]
        text = "".join(word + rng.choice([" ", "  ", "\n"]) for word in words)
        width = rng.randint(1, 9)
        check(module, text, width, oracle(text, width))
