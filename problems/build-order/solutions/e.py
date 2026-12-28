def order(tasks):
    """Return all tasks in an order in which each can be done."""
    # What still has to be done before each task. Sets, because a list may name a
    # task twice. The copies keep `tasks` unchanged.
    waiting = {name: set(before) for name, before in tasks.items()}

    # Tasks that are only named in a list wait for nothing.
    for before in tasks.values():
        for name in before:
            waiting.setdefault(name, set())

    result = []
    while waiting:
        ready = [name for name, before in waiting.items() if not before]

        # Something is left, but everything waits: there is a circle.
        if not ready:
            raise ValueError("the tasks wait for each other")

        # All of them can be done now, and none of them waits for another. So
        # take them all, in the order of the alphabet.
        done = sorted(ready)
        result += done
        for name in done:
            del waiting[name]

        # Nobody has to wait for them any more.
        for before in waiting.values():
            before.difference_update(done)
    return result
