import re


def evaluate(text):
    """Compute an expression by recursive descent.

    There is one function for every level of strength. Each one calls the next
    stronger level for its operands, so the grammar can be read off the code:

        total   = product (("+" | "-") product)*
        product = signed (("*" | "/") signed)*
        signed  = "-" signed | power
        power   = value ["^" signed]
        value   = number | "(" total ")"
    """
    # findall() skips everything that does not match, which is just spaces.
    tokens = re.findall(r"\d+|[-+*/^()]", text)
    position = 0

    def peek():
        return tokens[position] if position < len(tokens) else None

    def take():
        nonlocal position
        position += 1
        return tokens[position - 1]

    def total():
        result = product()
        while peek() in ("+", "-"):
            if take() == "+":
                result += product()
            else:
                result -= product()
        return result

    def product():
        result = signed()
        while peek() in ("*", "/"):
            if take() == "*":
                result *= signed()
            else:
                result = divide(result, signed())
        return result

    def signed():
        # The sign is weaker than "^": in -2^2 it applies to the whole power.
        if peek() == "-":
            take()
            return -signed()
        return power()

    def power():
        base = value()
        if peek() != "^":
            return base
        take()
        # The exponent may have a sign, and it contains all further powers.
        # That makes "^" work from right to left.
        exponent = signed()
        if exponent < 0:
            raise ValueError("negative exponent")
        return base ** exponent

    def value():
        if peek() == "(":
            take()
            result = total()
            take()  # The closing parenthesis.
            return result
        return int(take())

    return total()


def divide(a, b):
    # Python rounds down, so divide without signs and put the sign back. This
    # stays exact for numbers of any size.
    result = abs(a) // abs(b)
    return result if (a < 0) == (b < 0) else -result
