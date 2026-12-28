# Range map

Write a class `RangeMap` that gives values to ranges of whole numbers.

- `RangeMap()` starts empty.
- `set(start, end, value)`: every `x` with `start <= x < end` now has this value. Older values in that range are replaced,
  values outside it stay as they are.
- `clear(start, end)`: every `x` with `start <= x < end` has no value any more.
- `get(x)`: the value of `x`, or `None` if it has none.
- `ranges()`: the whole content as a list of `(start, end, value)` tuples in order, with as few ranges as possible. So two
  ranges that touch and have equal values are always one range.

`start < end` always holds, and `None` is never set as a value. Ranges can be as large as 10**12, so do not store every
number.
