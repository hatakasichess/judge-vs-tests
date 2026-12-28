"""Deterministic tests for Editor. Every test takes the solution module."""
import random


class Oracle:
    """Keeps all calls that had an effect, and builds the steps again from the beginning every time."""

    def __init__(self):
        self.calls = []

    def state(self):
        steps, position, typing = [("", "")], 0, False
        for call, value in self.calls:
            text = steps[position][0]
            if call == "undo":
                position, typing = position - 1, False
            elif call == "redo":
                position, typing = position + 1, False
            elif call == "type" and typing:
                steps[position] = (text + value, "")
            else:
                position += 1
                steps = steps[:position] + [(text + value if call == "type" else text[:max(0, len(text) - value)], "")]
                typing = call == "type"
        return steps[position][0], position, len(steps) - 1

    def do(self, call, value):
        text, position, last = self.state()
        possible = {"undo": position > 0, "redo": position < last, "type": bool(value), "delete": bool(value and text)}[call]
        if possible:
            self.calls.append((call, value))
        return possible


def play(module, script, expected):
    """`script`: "+ab" types, "-2" deletes, "u" and "r" undo and redo. `expected`: the text at the end."""
    editor = module.Editor()
    for step in script.split():
        if step[0] == "+":
            editor.type(step[1:])
        elif step[0] == "-":
            editor.delete(int(step[1:]))
        else:
            editor.undo() if step == "u" else editor.redo()
    assert editor.text() == expected, f"{script}: {editor.text()!r}, expected {expected!r}"


def test_type_and_delete(module):
    play(module, "+abc -1 +d", "abd")
    play(module, "+abc -5", "")


def test_undo_and_redo(module):
    play(module, "+abc -1 u", "abc")
    play(module, "+abc -1 u u", "")
    play(module, "+abc -1 u u r r", "ab")


def test_return_values(module):
    editor = module.Editor()
    assert editor.undo() is False and editor.redo() is False
    editor.type("a")
    assert editor.redo() is False and editor.undo() is True and editor.undo() is False
    assert editor.redo() is True and editor.redo() is False and editor.text() == "a"


def test_typing_is_one_step(module):
    play(module, "+a +b +c u", "")
    play(module, "+a -1 +b +c u", "")
    play(module, "+a +b -1 -1 u", "a")


def test_undo_ends_typing(module):
    play(module, "+a -1 u +b u", "a")
    play(module, "+a -1 +b u +c +d u", "")


def test_redo_ends_typing(module):
    play(module, "+a u r +b u", "a")


def test_new_change_ends_redo(module):
    play(module, "+a -1 u +b r", "ab")
    play(module, "+ab -1 u -2 r", "")


def test_calls_without_effect(module):
    play(module, "+a u + r", "a")
    play(module, "+a u -1 r", "a")
    play(module, "+a -0 +b u", "")
    play(module, "+ab -0", "ab")


def test_random_calls(module):
    rng = random.Random(13)
    for _ in range(1500):
        editor, oracle, script = module.Editor(), Oracle(), []
        for _ in range(14):
            call = rng.choice(["type", "type", "delete", "undo", "undo", "redo", "redo"])
            value = {"type": rng.choice(["a", "bc", ""]), "delete": rng.randint(0, 3)}.get(call)
            script.append((call, value))
            got = getattr(editor, call)(*([] if value is None else [value]))
            wanted = oracle.do(call, value)
            if value is None:
                assert got is wanted, f"{script}: returned {got}, expected {wanted}"
            assert editor.text() == oracle.state()[0], f"{script}: {editor.text()!r}, expected {oracle.state()[0]!r}"
