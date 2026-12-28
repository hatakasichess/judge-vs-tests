import re


def evaluate(text):
    """Compute an expression by precedence climbing.

    `climb(weakest)` reads one operand and then all operators that are at least
    as strong as `weakest`. Stronger operators are read by the recursive call
    for the right operand.
    """
    # findall() skips everything that does not match, which is just spaces.
    # The list is reversed, so that pop() takes the next token.
    tokens = re.findall(r"\d+|[-+*/^()]", text)[::-1]
    strength = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}

    def operand():
        token = tokens.pop()
        if token == "-":
            # A sign is weaker than "^" only, so it belongs to the whole power
            # that follows it. This also covers several signs in a row, and signs
            # after any operator, as in 2*-3 or 2^-1.
            return -climb(strength["^"])
        if token == "(":
            result = climb(1)
            tokens.pop()  # The closing parenthesis.
            return result
        return int(token)

    def climb(weakest):
        left = operand()
        while tokens and strength.get(tokens[-1], 0) >= weakest:
            operator = tokens.pop()
            # For operators that work from left to right, the right operand may
            # only contain stronger ones. "^" works from right to left, so its
            # right operand may contain "^" again.
            level = strength[operator]
            right = climb(level if operator == "^" else level + 1)
            left = apply(operator, left, right)
        return left

    return climb(1)


def apply(operator, left, right):
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    if operator == "^":
        if right < 0:
            raise ValueError("negative exponent")
        return left ** right
    # Python rounds down, so divide without signs and put the sign back. This
    # stays exact for numbers of any size.
    result = abs(left) // abs(right)
    return result if (left < 0) == (right < 0) else -result
