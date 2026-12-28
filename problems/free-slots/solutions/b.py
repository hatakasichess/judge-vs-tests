def free_slots(day_start, day_end, bookings, min_length):
    """Return the free stretches of the day that last at least `min_length`.

    Sweeps over the bookings from left to right. `cursor` is always the earliest
    minute that is not yet known to be occupied.
    """
    # Bookings of zero length occupy nothing. Dropping them here keeps them from
    # splitting a free slot in two. sorted() also makes a copy, so the caller's
    # list stays as it is.
    occupied = sorted((start, end) for start, end in bookings if start < end)

    slots = []

    # Starting at day_start means that time before the day is never reported.
    cursor = day_start

    for start, end in occupied:
        # The stretch between the cursor and the next booking is free. If the
        # booking overlaps an earlier one, the difference is negative and
        # nothing is added.
        if start - cursor >= min_length:
            slots.append((cursor, start))

        # Use max() because a booking can lie completely inside an earlier one,
        # and then the cursor must not move back.
        cursor = max(cursor, end)

    # Whatever remains between the last booking and the end of the day. If the
    # last booking runs past the end of the day, the difference is negative.
    if day_end - cursor >= min_length:
        slots.append((cursor, day_end))

    return slots
