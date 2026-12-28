import textwrap


def wrap(text, width):
    lines = textwrap.wrap(text, width)
    result = []
    for line in lines[:-1]:
        words = line.split()
        while len(words) > 1 and len(" ".join(words)) < width:
            words[0] += " "
        result.append(" ".join(words))
    return result + lines[-1:]
