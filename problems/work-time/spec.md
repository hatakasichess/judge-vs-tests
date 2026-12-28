# Counting working time

A week has 7 days of 1440 minutes. A moment is a whole number: the minutes since the start of a week, day 0, 0:00. It can be larger than one week, 10080, and the
working hours repeat every week.

Write a function `finish(start, minutes, hours)` that says when a piece of work is done.

- `hours` is a list of 7 lists, one for each day. Each holds the working hours of the day as `(open, close)` tuples in minutes since 0:00, with
  `0 <= open < close <= 1440`. They are in order, and there is a break between two of them. A day without work has an empty list, but at least one day of the week has working hours.
- The work begins at the moment `start` and needs `minutes` minutes of working time. Time outside of the working hours does not count.
- The result is the **earliest** moment, not before `start`, up to which `minutes` minutes of working time have passed since `start`.

So work that is done exactly at closing time ends at closing time, and not when it opens again. If `minutes` is 0, the result is `start`. `start` and `minutes` are 0 or
more. `minutes` can be up to 10**6.
