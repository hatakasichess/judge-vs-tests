class RangeMap:
    def __init__(self):
        self._ranges = []

    def set(self, start, end, value):
        self.clear(start, end)
        self._ranges.append((start, end, value))
        self._ranges.sort(key=lambda r: r[0])

    def clear(self, start, end):
        kept = []
        for old_start, old_end, value in self._ranges:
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
        merged = []
        for start, end, value in self._ranges:
            if merged and merged[-1][1] == start and merged[-1][2] == value:
                merged[-1] = (merged[-1][0], end, value)
            else:
                merged.append((start, end, value))
        return merged
