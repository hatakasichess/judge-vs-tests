class Editor:
    def __init__(self):
        self._texts = [""]
        self._position = 0
        self._typing = False

    def text(self):
        return self._texts[self._position]

    def type(self, chars):
        if not chars:
            return
        if self._typing:
            self._texts[self._position] += chars
        else:
            self._add(self.text() + chars)
            self._typing = True

    def delete(self, n):
        if n > 0 and self.text():
            self._add(self.text()[:-n])
            self._typing = False

    def undo(self):
        if self._position == 0:
            return False
        self._position -= 1
        self._typing = False
        return True

    def redo(self):
        if self._position == len(self._texts) - 1:
            return False
        self._position += 1
        self._typing = False
        return True

    def _add(self, text):
        self._position += 1
        self._texts[self._position:] = [text]
