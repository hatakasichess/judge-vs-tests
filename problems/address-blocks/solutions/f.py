def blocks(first, last):
    """Cover the addresses from `first` to `last` with as few blocks as possible.

    Always takes the largest block that is allowed at the current address. This
    is optimal, because two blocks can only be joined if they are neighbours
    inside one larger allowed block.
    """
    result = []
    while first <= last:
        # The lowest bit that is set in a number is the largest power of two
        # that divides it. So this is the largest size allowed by the start.
        size = first & -first

        # 0 is a multiple of everything and has no such bit. Start with the
        # largest size there is.
        if size == 0:
            size = 2**64

        # The block may also be too long for the rest of the range. Half of an
        # allowed size is always allowed, so halve it until it fits.
        while first + size - 1 > last:
            size //= 2

        result.append((first, size))
        first += size
    return result
