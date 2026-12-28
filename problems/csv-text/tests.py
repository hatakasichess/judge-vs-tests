"""Deterministic tests for parse. Every test takes the solution module."""
import random


def cases(module, expected):
    for text, wanted in expected.items():
        got = module.parse(text)
        assert got == wanted, f"parse({text!r}) = {got}, expected {wanted}"


def test_plain_fields(module):
    cases(module, {"a,b\nc,d\n": [["a", "b"], ["c", "d"]], " a , b": [[" a ", " b"]], "a\nb,c,d\n": [["a"], ["b", "c", "d"]]})


def test_end_of_last_row(module):
    cases(module, {"": [], "a": [["a"]], "a\n": [["a"]], "a\r\n": [["a"]]})


def test_both_line_ends(module):
    cases(module, {"a,b\r\nc\nd\r\n": [["a", "b"], ["c"], ["d"]]})


def test_empty_fields(module):
    cases(module, {",": [["", ""]], "a,\n,b\n": [["a", ""], ["", "b"]], "a,": [["a", ""]], ",,\r\n": [["", "", ""]]})


def test_empty_lines(module):
    cases(module, {"\n": [[""]], "\n\n": [[""], [""]], "a\n\nb": [["a"], [""], ["b"]], "\r\n": [[""]]})


def test_quotes(module):
    cases(module, {
        '"a,b",c': [["a,b", "c"]],
        '"say ""hi""",x\n': [['say "hi"', "x"]],
        '""""': [['"']],
        '"",a\n': [["", "a"]],
        '" a "': [[" a "]],
    })


def test_line_ends_inside_quotes(module):
    cases(module, {'"a\nb",c\n': [["a\nb", "c"]], '"a\r\nb"\r\nc': [["a\r\nb"], ["c"]], '"\r"': [["\r"]], '"a\n"': [["a\n"]]})


def test_quoted_empty_field_at_the_end(module):
    cases(module, {'""': [[""]], 'a\n""': [["a"], [""]], 'a,""': [["a", ""]], '""\n': [[""]]})


def test_random_rows(module):
    """Writes random rows as text, with a random choice wherever the rules leave one, and reads them back."""
    rng = random.Random(5)
    for _ in range(4000):
        rows = [["".join(rng.choices(['a', ' ', ',', '"', '\n', '\r', '\r\n'], k=rng.choice([0, 0, 1, 2, 3])))
                 for _ in range(rng.randint(1, 3))] for _ in range(rng.randint(1, 3))]
        text = ""
        for number, row in enumerate(rows):
            fields = [f'"{field.replace(chr(34), chr(34) * 2)}"' if set(field) & set(',"\r\n') or rng.random() < 0.3 else field
                      for field in row]
            text += ",".join(fields)
            # Without its line end, a last row that is an empty line would be no row at all.
            if number < len(rows) - 1 or fields == [""] or rng.random() < 0.5:
                text += rng.choice(["\n", "\r\n"])
        cases(module, {text: rows})
