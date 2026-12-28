# Undo and redo in an editor

Write a class `Editor` for a text that is only changed at its end.

- `Editor()` starts with an empty text. `text()` returns the current text.
- `type(chars)` adds a string at the end.
- `delete(n)` removes the last `n` characters, or all of them if there are fewer. `n` is 0 or more.
- `undo()` takes back the last *step* that is not taken back yet. It returns `True`, or `False` if there is none.
- `redo()` does the step again that was taken back last. It returns `True`, or `False` if there is none.

What a step is:

1. Several calls of `type` directly after each other are one step together. Any other call that changes the text or takes a step back or does it again
   ends this step: a later `type` starts a new one.
2. Every call of `delete` is a step of its own.
3. A new change by `type` or `delete` makes `redo` impossible for everything that was taken back before.
4. Calls that change nothing have no effect at all, as if they had not been made: `type("")`, a `delete` that removes nothing, and `undo` or `redo`
   that return `False`. They are not steps, they end no step, and `redo` stays possible.
