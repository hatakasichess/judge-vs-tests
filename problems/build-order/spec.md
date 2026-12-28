# Order of tasks

Some tasks can only be done after others. Write a function `order(tasks)` that finds the order.

- `tasks` is a dictionary. A key is the name of a task, the value is the list of tasks that must be done before it.
- A list may name the same task more than once. That means the same as naming it once.
- A list may name a task that is not a key. It is a task like all others and has nothing that must be done before it.
- The result is a list with every task exactly once, each one after everything that must be done before it.
- Usually several orders are possible. At **every** place of the list stands the alphabetically first of all tasks that can be done at that moment.
- If the tasks wait for each other in a circle, or a task waits for itself, no order exists. Then `ValueError` is raised.

The dictionary must not be changed.
