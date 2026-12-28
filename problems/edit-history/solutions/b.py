class Editor:
    """An editor that remembers texts.

    `_past` holds the text before every step that can be taken back, and
    `_future` the text after every step that can be done again. The next one
    is the last in both lists.
    """

    def __init__(self):
        self._text = ""
        self._past = []
        self._future = []
        # True while a call of type() still belongs to the last step.
        self._typing = False

    def text(self):
        return self._text

    def type(self, chars):
        self._change(self._text + chars, typing=True)

    def delete(self, n):
        # A slice with a negative end would be a mistake for n = 0 or for a large
        # n, so compute the length that stays.
        self._change(self._text[:max(0, len(self._text) - n)], typing=False)

    def undo(self):
        return self._move(self._past, self._future)

    def redo(self):
        return self._move(self._future, self._past)

    def _change(self, text, typing):
        # A call that changes nothing must leave no trace.
        if text == self._text:
            return
        # Typing goes on: the text before the step is already stored.
        if not (typing and self._typing):
            self._past.append(self._text)
        self._typing = typing
        self._text = text
        # After a new change, the steps that were taken back are lost.
        self._future.clear()

    def _move(self, source, target):
        if not source:
            return False
        # The way back from the new place leads to the current text.
        target.append(self._text)
        self._text = source.pop()
        # Whatever is typed from now on is a new step.
        self._typing = False
        return True
