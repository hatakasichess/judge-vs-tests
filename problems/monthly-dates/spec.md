# Dates of regular payments

Write a function `payments(first, months, count)` that returns the dates of `count` payments as a list of `datetime.date`, in order.

- Payment number `i` (counted from 0) is planned `i * months` months after `first`, on the same day of the month as `first`.
- If that month has no such day, it is planned on the last day of the month.
- A payment planned on a Saturday or Sunday moves to the Friday before. If that Friday is in an earlier month, it moves to the
  Monday after instead.

The first two rules always start from `first` itself, never from another payment. All three rules also hold for payment 0.
`months` is 1 or more, `count` is 0 or more, and all dates lie before the year 9000.
