from bisect import bisect_left, insort


def medians(values, size):
    """Return the median of every window of `size` neighbouring numbers.

    Keeps the current window as a sorted list. Going one step to the right
    removes one number from it and adds one.
    """
    if len(values) < size:
        return []

    # sorted() makes a new list, so `values` stays as it is.
    window = sorted(values[:size])
    result = [_middle(window)]

    for old, new in zip(values, values[size:]):
        # Equal numbers are the same for the median, so it does not matter which
        # of them is removed.
        window.pop(bisect_left(window, old))
        insort(window, new)

        # If both numbers are on the same side of the median, the middle of the
        # window stays where it is. This holds only for an odd size: with an even
        # one, one of the two numbers in the middle can still change.
        median = result[-1]
        if size % 2 == 1 and ((old < median and new < median) or (old > median and new > median)):
            result.append(median)
        else:
            result.append(_middle(window))
    return result


def _middle(window):
    # For an odd size both indexes are the same, and the sum is twice the number
    # in the middle. "//" rounds down, also below zero.
    size = len(window)
    return (window[(size - 1) // 2] + window[size // 2]) // 2
