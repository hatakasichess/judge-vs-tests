class RangeMap:
    def __init__(self):
        self.l = []

    def set(self, start, end, value):
        self.l = self.l + [[start, end, value]]

    def clear(self, start, end):
        self.l = self.l + [[start, end, None]]

    def get(self, x):
        i = len(self.l) - 1
        while i >= 0:
            if not (x < self.l[i][0]):
                if x < self.l[i][1]:
                    return self.l[i][2]
            i = i - 1

    def ranges(self):
        p = []
        for q in self.l:
            if q[0] not in p:
                p = p + [q[0]]
            if q[1] not in p:
                p = p + [q[1]]
        p.sort()
        o = []
        a = None
        v = None
        for n in p:
            w = self.get(n)
            if w is None and v is None:
                continue
            if v is None:
                a = n
                v = w
            else:
                if w is None:
                    o = o + [(a, n, v)]
                    v = None
                else:
                    if not (w == v):
                        o = o + [(a, n, v)]
                        a = n
                        v = w
        return o
