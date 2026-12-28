class RangeMap:
    def __init__(self):
        self._ranges = []

    def set(self, start, end, value):
        self.clear(start, end)
        self._ranges.append((start, end, value))
        self._ranges.sort(key=lambda r: r[0])
        merged = []
        for r in self._ranges:
            if merged and merged[-1][1] == r[0] and merged[-1][2] == r[2]:
                merged[-1] = (merged[-1][0], r[1], r[2])
            else:
                merged.append(r)
        self._ranges = merged

    def clear(self, start, end):
        kept = []
        for old_start, old_end, value in self._ranges:
            if old_end <= start or old_start >= end:
                kept.append((old_start, old_end, value))
            elif old_start < start:
                kept.append((old_start, start, value))
            elif old_end > end:
                kept.append((end, old_end, value))
        self._ranges = kept

    def get(self, x):
        for start, end, value in self._ranges:
            if start <= x < end:
                return value
        return None

    def ranges(self):
        return list(self._ranges)
