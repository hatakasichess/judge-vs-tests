class RangeMap:
    """Values for ranges of whole numbers.

    The content is a sorted list of ranges that never overlap. Every change
    first cuts a hole into the list and then, for set(), fills it again.
    """

    def __init__(self):
        self._ranges = []

    def set(self, start, end, value):
        self.clear(start, end)

        # The hole is empty now, so at most one range ends exactly where the
        # new one starts, and at most one starts exactly where it ends.
        left = next((r for r in self._ranges if r[1] == start and r[2] == value), None)
        right = next((r for r in self._ranges if r[0] == end and r[2] == value), None)

        # Join the new range with every neighbour of equal value, so that the list
        # stays as short as possible. There can be one on each side.
        if left is not None:
            self._ranges.remove(left)
            start = left[0]
        if right is not None:
            self._ranges.remove(right)
            end = right[1]

        self._ranges.append((start, end, value))
        self._ranges.sort(key=lambda r: r[0])

    def clear(self, start, end):
        kept = []
        for old_start, old_end, value in self._ranges:
            # What sticks out on the left and on the right of the hole stays.
            # A range that surrounds the hole leaves two pieces.
            if old_start < start:
                kept.append((old_start, min(old_end, start), value))
            if old_end > end:
                kept.append((max(old_start, end), old_end, value))
        self._ranges = kept

    def get(self, x):
        for start, end, value in self._ranges:
            if start <= x < end:
                return value
        return None

    def ranges(self):
        return list(self._ranges)
