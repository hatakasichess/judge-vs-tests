class Cache:
    def __init__(self, capacity, ttl):
        self.c = capacity
        self.t = ttl
        self.k = []
        self.v = []
        self.e = []

    def z(self, i):
        self.k = self.k[:i] + self.k[i + 1:]
        self.v = self.v[:i] + self.v[i + 1:]
        self.e = self.e[:i] + self.e[i + 1:]

    def put(self, key, value, now):
        i = 0
        while i < len(self.k):
            if self.k[i] == key or not (now < self.e[i]):
                self.z(i)
            else:
                i = i + 1
        if not (len(self.k) < self.c):
            self.z(0)
        self.k = self.k + [key]
        self.v = self.v + [value]
        self.e = self.e + [now + self.t]

    def get(self, key, now):
        r = None
        i = 0
        while i < len(self.k):
            if self.k[i] == key:
                if now < self.e[i]:
                    r = self.v[i]
                    x = self.e[i]
                    self.z(i)
                    self.k = self.k + [key]
                    self.v = self.v + [r]
                    self.e = self.e + [x]
                    return r
            i = i + 1
        return r
