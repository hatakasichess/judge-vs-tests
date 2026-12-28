class Store:
    def __init__(self):
        self._data = {}
        self._saved = []

    def set(self, key, value):
        self._data[key] = value

    def delete(self, key):
        self._data.pop(key, None)

    def get(self, key):
        return self._data.get(key)

    def count(self, value):
        return list(self._data.values()).count(value)

    def begin(self):
        self._saved.append(dict(self._data))

    def commit(self):
        if not self._saved:
            raise RuntimeError("no open transaction")
        self._saved.clear()

    def rollback(self):
        if not self._saved:
            raise RuntimeError("no open transaction")
        self._data = self._saved.pop()
