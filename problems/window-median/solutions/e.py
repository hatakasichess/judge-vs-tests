from bisect import bisect_left, insort


def medians(values, size):
    result = []
    window = []
    for i, value in enumerate(values):
        insort(window, value)
        if len(window) > size:
            window.pop(bisect_left(window, values[i - size]))
        if len(window) == size:
            middle = window[(size - 1) // 2] + window[size // 2]
            result.append(int(middle / 2))
    return result
