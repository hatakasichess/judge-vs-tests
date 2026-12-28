def blocks(first, last):
    result = []
    while first <= last:
        size = 1
        while first + size * 2 - 1 <= last:
            size *= 2
        result.append((first, size))
        first += size
    return result
