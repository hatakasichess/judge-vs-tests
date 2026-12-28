import re


def matches(pattern, name):
    parts = []
    i = 0
    while i < len(pattern):
        char = pattern[i]
        if pattern.startswith("**", i):
            parts.append(".*")
            i += 1
        elif char == "*":
            parts.append("[^/]*")
        elif char == "?":
            parts.append("[^/]")
        elif char == "[":
            end = pattern.index("]", i)
            chars = pattern[i + 1:end].replace("^", r"\^")
            parts.append(f"[^/{chars[1:]}]" if chars[0] == "!" else f"[{chars}]")
            i = end
        elif char == "\\":
            i += 1
            parts.append(re.escape(pattern[i]))
        else:
            parts.append(re.escape(char))
        i += 1
    return re.fullmatch("".join(parts), name, re.DOTALL) is not None
