def changes(old, new):
    result = []
    for key in sorted(set(old) | set(new)):
        if old.get(key) is None:
            result.append(("add", (key,), new[key]))
        elif new.get(key) is None:
            result.append(("remove", (key,), old[key]))
        elif old[key] != new[key]:
            result.append(("change", (key,), old[key], new[key]))
    return result
