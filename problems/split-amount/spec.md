# Split an amount

Write a function `split_amount(total, weights)` that divides an amount of money between people.

- `total` is a whole number of cents, 0 or more. It can be large: up to 10**18.
- `weights` is a list of whole numbers, 0 or more. Person `i` should get the part `weights[i] / sum(weights)` of the
  total.
- Return a list of whole numbers of cents, in the same order as `weights`. It must add up to exactly `total`.

Exact parts are usually not whole cents, so the function works like this:

1. Everyone gets their exact part rounded down.
2. The cents that are left over go to different people, one cent each, starting with the largest exact remainder
   (the fraction that was cut off in step 1).
3. If two people have exactly the same remainder, the one who comes first in the list goes first.

Raise `ValueError` if `weights` is empty or all weights are 0. Other invalid input does not occur. The function must
not change the list it receives.

Example: `split_amount(100, [1, 1, 1])` returns `[34, 33, 33]`.
