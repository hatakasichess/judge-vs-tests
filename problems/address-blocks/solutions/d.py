def blocks(first, last):
    result = []
    while first <= last:
        size = first & -first or 2**64
        while size > last - first + 1:
            size //= 2
        result.append((first, size))
        first += size
    return result
