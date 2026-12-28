# Store with nested transactions

Write a class `Store` that maps keys to values and can take back changes.

- `set(key, value)` and `delete(key)` change the content. Deleting a missing key does nothing.
- `get(key)` returns the current value, or `None` if the key is missing. `None` is never stored as a value.
- `count(value)` returns how many keys currently have this value.
- `begin()` opens a transaction. If one is already open, the new one is inside it.
- `rollback()` closes the innermost open transaction and undoes every change made since its `begin()`, including changes from
  transactions inside it that were committed.
- `commit()` closes the innermost open transaction and keeps its changes. If it was inside another transaction, the changes now
  belong to that one, so they are undone if that one is rolled back.
- `commit()` and `rollback()` raise `RuntimeError` if no transaction is open.

All reads see all changes made so far, committed or not.
