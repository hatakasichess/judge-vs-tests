from bisect import bisect_right


class RangeMap:
    """Values for ranges of whole numbers.

    The content is stored as points where the value changes: `_values[i]` holds
    from `_points[i]` up to `_points[i + 1]`. None means "no value".
    """

    def __init__(self):
        # Before the first point nothing has a value.
        self._points = []
        self._values = []

    def set(self, start, end, value):
        self._replace(start, end, value)

    def clear(self, start, end):
        # No value is just another value here.
        self._replace(start, end, None)

    def get(self, x):
        # The last point that is not larger than x decides.
        i = bisect_right(self._points, x) - 1
        return self._values[i] if i >= 0 else None

    def ranges(self):
        result = []
        # The last value is always None, because every change has an end. So
        # every range has a next point.
        for i, value in enumerate(self._values):
            if value is not None:
                result.append((self._points[i], self._points[i + 1], value))
        return result

    def _replace(self, start, end, value):
        # Read this before the points change: it holds again from `end` on.
        after = self.get(end)

        changes = [(p, v) for p, v in zip(self._points, self._values) if p < start]
        changes += [(start, value), (end, after)]
        changes += [(p, v) for p, v in zip(self._points, self._values) if p > end]

        # Drop points where nothing changes. This joins ranges that touch and
        # have equal values.
        self._points, self._values = [], []
        previous = None
        for point, current in changes:
            if current != previous:
                self._points.append(point)
                self._values.append(current)
                previous = current
