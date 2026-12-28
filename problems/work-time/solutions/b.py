WEEK = 7 * 1440


def finish(start, minutes, hours):
    """Return the moment when `minutes` of working time have passed since `start`."""
    # Nothing to do. This also makes sure below that some work is always left.
    if minutes == 0:
        return start

    # The working hours of one week, as moments.
    week = [
        (day * 1440 + opening, day * 1440 + closing)
        for day, times in enumerate(hours)
        for opening, closing in times
    ]

    # Begin with the week in which the work begins.
    monday = start - start % WEEK
    left = minutes
    while True:
        for opening, closing in week:
            # The first working hours may have begun before the work, or be over
            # already. Then `begin` is after `end`, and nothing is available.
            begin = max(monday + opening, start)
            end = monday + closing
            available = max(0, end - begin)

            # As long as less is left than there is time, the work is done within
            # these hours. Otherwise use them up and go on with the next ones.
            if left < available:
                return begin + left
            left -= available
        monday += WEEK
