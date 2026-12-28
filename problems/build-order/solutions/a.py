def order(tasks):
    result = []

    def visit(task):
        if task in result:
            return
        for before in sorted(tasks.get(task, [])):
            visit(before)
        result.append(task)

    for task in sorted(tasks):
        visit(task)
    return result
