class Store:
    def __init__(self):
        self._data = {}
        self._undo = []

    def set(self, key, value):
        self._remember(key)
        self._data[key] = value

    def delete(self, key):
        self._remember(key)
        self._data.pop(key, None)

    def get(self, key):
        return self._data.get(key)

    def count(self, value):
        return sum(1 for v in self._data.values() if v == value)

    def begin(self):
        self._undo.append({})

    def commit(self):
        if not self._undo:
            raise RuntimeError("no open transaction")
        changes = self._undo.pop()
        if self._undo:
            self._undo[-1] = changes | self._undo[-1]

    def rollback(self):
        if not self._undo:
            raise RuntimeError("no open transaction")
        for key, value in self._undo.pop().items():
            if value is None:
                self._data.pop(key, None)
            else:
                self._data[key] = value

    def _remember(self, key):
        if self._undo and key not in self._undo[-1]:
            self._undo[-1][key] = self._data.get(key)
