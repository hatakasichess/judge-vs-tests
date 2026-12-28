# Free time slots

Write a function `free_slots(day_start, day_end, bookings, min_length)` that finds the free time in a day.

- All times are whole minutes. `day_start < day_end`, and `min_length` is 1 or more.
- `bookings` is a list of `(start, end)` pairs with `start <= end`. A booking occupies the time from `start` up to but
  not including `end`.
- Return the free slots as a list of `(start, end)` tuples in order of time. A free slot is a stretch of time inside the
  day that no booking occupies, made as long as possible.
- Leave out slots shorter than `min_length`.

About the bookings:

- They come in any order and may overlap, touch or contain each other.
- They may begin before the day starts, end after it ends, or lie completely outside the day. Time outside the day is never
  free.
- A booking with `start == end` occupies no time, so it has no effect at all.

The function must not change the list it receives.

Example: `free_slots(540, 1020, [(600, 660), (720, 780)], 60)` returns `[(540, 600), (660, 720), (780, 1020)]`.
