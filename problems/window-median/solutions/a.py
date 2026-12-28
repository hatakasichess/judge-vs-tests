from bisect import bisect_left, insort


def medians(values, size):
    result = []
    window = []
    for i, value in enumerate(values):
        insort(window, value)
        if len(window) > size:
            window.pop(bisect_left(window, values[i - size]))
        if len(window) == size:
            result.append((window[(size - 1) // 2] + window[size // 2]) // 2)
    return result
