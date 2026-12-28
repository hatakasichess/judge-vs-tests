class RangeMap:
    def __init__(self):
        self._ranges = []

    def set(self, start, end, value):
        self._ranges.append((start, end, value))

    def clear(self, start, end):
        self._ranges = [r for r in self._ranges if r[1] <= start or r[0] >= end]

    def get(self, x):
        for start, end, value in reversed(self._ranges):
            if start <= x < end:
                return value
        return None

    def ranges(self):
        return sorted(self._ranges, key=lambda r: r[0])
