import math


def blocks(first, last):
    result = []
    while first <= last:
        size = 2 ** int(math.log2(last - first + 1))
        if first:
            size = min(size, first & -first)
        result.append((first, size))
        first += size
    return result
