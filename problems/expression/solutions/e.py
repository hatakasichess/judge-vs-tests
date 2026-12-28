import re


def evaluate(text):
    if not re.fullmatch(r"[\d+\-*/^() ]+", text):
        raise ValueError("unexpected character")
    return eval(text.replace("^", "**").replace("/", "//"))
