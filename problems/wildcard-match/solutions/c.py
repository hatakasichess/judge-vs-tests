import re


def matches(pattern, name):
    """Translate the pattern to a regular expression and try it on the name."""
    # The order matters: "**" has to be tried before "*". Since the last part
    # takes any character, the parts always cover the whole pattern.
    parts = re.findall(r"\*\*|\\.|\[[^\]]+\]|.", pattern, re.DOTALL)

    # DOTALL, because a name may contain line breaks, and fullmatch(), because
    # the pattern describes the whole name.
    return re.fullmatch("".join(map(_translate, parts)), name, re.DOTALL) is not None


def _translate(part):
    if part == "**":
        return ".*"
    if part == "*":
        return "[^/]*"
    if part == "?":
        return "[^/]"

    # A set. Ranges look the same in a regular expression. A "^" does not: it
    # would turn the set around, so take away its meaning.
    if len(part) > 1 and part[0] == "[":
        chars = part[1:-1].replace("^", r"\^")
        # Everything outside of the set is allowed, except for the slash.
        return f"[^/{chars[1:]}]" if chars[0] == "!" else f"[{chars}]"

    # A single character, with or without a backslash before it. escape() makes
    # sure that it stands for itself.
    return re.escape(part[-1])
