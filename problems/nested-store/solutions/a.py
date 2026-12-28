class Store:
    def __init__(self):
        self.a = [[]]

    def f(self):
        d = []
        for l in self.a:
            for p in l:
                x = []
                for q in d:
                    if not (q[0] == p[0]):
                        x = x + [q]
                if len(p) == 2:
                    x = x + [p]
                d = x
        return d

    def set(self, key, value):
        self.a[len(self.a) - 1] = self.a[len(self.a) - 1] + [(key, value)]

    def delete(self, key):
        self.a[len(self.a) - 1] = self.a[len(self.a) - 1] + [(key,)]

    def get(self, key):
        r = None
        for p in self.f():
            if p[0] == key:
                r = p[1]
        return r

    def count(self, value):
        n = 0
        for p in self.f():
            if p[1] == value:
                n = n + 1
        return n

    def begin(self):
        self.a = self.a + [[]]

    def commit(self):
        if not (len(self.a) > 1):
            raise RuntimeError
        z = self.a[len(self.a) - 1]
        self.a = self.a[:len(self.a) - 1]
        self.a[len(self.a) - 1] = self.a[len(self.a) - 1] + z

    def rollback(self):
        if not (len(self.a) > 1):
            raise RuntimeError
        self.a = self.a[:len(self.a) - 1]
