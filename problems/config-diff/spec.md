# Differences between two configurations

A configuration is a nested dictionary. Keys are strings. A value is a string, a whole number, a float, `True`, `False`, `None`, a list of values, or
another dictionary of this kind.

Write a function `changes(old, new)` that returns the differences as a list of tuples:

- `("add", path, value)` if only `new` has something at this path,
- `("remove", path, value)` if only `old` has something at this path,
- `("change", path, old_value, new_value)` if both have something there, but not the same.

Rules:

1. A path is a tuple of keys, from the outside to the inside.
2. If both have a dictionary at a path, the differences inside are listed one by one, and the dictionary itself is not listed. In every other case, the value
   is listed as a whole.
3. Two values are the same only if they have the same type and the same content. So `1`, `1.0` and `True` are three different values, also inside of lists
   and of dictionaries in lists. The order of keys in a dictionary does not matter.
4. A key with the value `None` is there. It is not the same as a missing key.
5. The list is sorted by path.
