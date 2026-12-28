class Editor:
    def __init__(self):
        self._text = ""
        self._past = []
        self._future = []

    def text(self):
        return self._text

    def type(self, chars):
        self._past.append(self._text)
        self._text += chars

    def delete(self, n):
        self._past.append(self._text)
        self._text = self._text[:-n]

    def undo(self):
        if not self._past:
            return False
        self._future.append(self._text)
        self._text = self._past.pop()
        return True

    def redo(self):
        if not self._future:
            return False
        self._past.append(self._text)
        self._text = self._future.pop()
        return True
