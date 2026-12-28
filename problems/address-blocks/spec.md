# Blocks of addresses

Addresses are whole numbers from 0 to 2**64 - 1. A *block* is a range of addresses whose size is a power of two (1, 2, 4, ...) and whose
first address is a multiple of its size.

Write a function `blocks(first, last)` that covers all addresses from `first` to `last`, both included, with as few blocks as
possible. The blocks do not overlap and contain no other address. Return them in order as a list of `(start, size)` tuples.

For example, `blocks(3, 8)` is `[(3, 1), (4, 4), (8, 1)]`. `first <= last` always holds. The list never needs more than 126 blocks, so do not
go through all addresses one by one.
