def free_slots(day_start, day_end, bookings, min_length):
    slots = []
    cursor = day_start
    for start, end in sorted(bookings):
        if end <= day_start or start >= day_end:
            continue
        if start - cursor >= min_length:
            slots.append((cursor, start))
        cursor = max(cursor, end)
    if day_end - cursor >= min_length:
        slots.append((cursor, day_end))
    return slots
