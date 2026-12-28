# Whole number calculator

Write a function `evaluate(text)` that computes an arithmetic expression with whole numbers and returns a whole number.

- Numbers are written with digits only. They can be as large as you like, for example 10**30.
- Operators: `+`, `-`, `*`, `/`, `^` (power) and the minus sign in front of a value, as in `-3` or `-(1 + 2)`.
- Parentheses work as usual. Spaces may stand anywhere except inside a number, and mean nothing.

From strongest to weakest:

1. `^`, from right to left: `2^3^2` is `2^(3^2)`.
2. The minus sign in front of a value. So `-2^2` is `-(2^2)`, which is `-4`. A minus sign may also stand right after any
   operator, also several in a row: `2*-3`, `--5`, `2^-1`.
3. `*` and `/`, from left to right.
4. `+` and `-`, from left to right.

`/` divides and rounds toward zero: `-7/2` is `-3`. Division by zero raises `ZeroDivisionError`. A power with a negative exponent
raises `ValueError`.

The text is always a valid expression.
