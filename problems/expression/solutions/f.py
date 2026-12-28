import re


def evaluate(text):
    tokens = re.findall(r"\d+|[-+*/^()]", text)
    tokens.reverse()

    def total():
        result = product()
        while tokens and tokens[-1] in "+-":
            if tokens.pop() == "+":
                result += product()
            else:
                result -= product()
        return result

    def product():
        result = signed()
        while tokens and tokens[-1] in "*/":
            if tokens.pop() == "*":
                result *= signed()
            else:
                divisor = signed()
                quotient = abs(result) // abs(divisor)
                result = quotient if (result < 0) == (divisor < 0) else -quotient
        return result

    def signed():
        if tokens[-1] == "-":
            tokens.pop()
            return -signed()
        return power()

    def power():
        base = value()
        if tokens and tokens[-1] == "^":
            tokens.pop()
            exponent = signed()
            if exponent < 0:
                raise ValueError("negative exponent")
            return base ** exponent
        return base

    def value():
        token = tokens.pop()
        if token == "(":
            result = total()
            tokens.pop()
            return result
        return int(token)

    return total()
