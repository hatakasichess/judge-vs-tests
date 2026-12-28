# Median of a sliding window

Write a function `medians(values, size)`. For every `size` neighbouring numbers in the list `values`, from left to right, it computes the
median. It returns all medians as a list of whole numbers.

- `values` holds whole numbers, also negative ones, up to 10**18 away from 0. `size` is 1 or more.
- To find the median of a window, sort it. If `size` is odd, the median is the number in the middle. If `size` is even, it is the sum of the two
  numbers in the middle, divided by 2 and rounded **down**, so that -3 and -2 give -3.
- If the list has fewer than `size` numbers, the result is `[]`.
- The list `values` must not be changed.
