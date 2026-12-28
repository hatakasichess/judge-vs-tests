def changes(old, new, path=()):
    result = []
    for key in sorted(old.keys() | new.keys()):
        here = (*path, key)
        if key not in old:
            result.append(("add", here, new[key]))
        elif key not in new:
            result.append(("remove", here, old[key]))
        elif isinstance(old[key], dict) and isinstance(new[key], dict):
            result += changes(old[key], new[key], here)
        elif old[key] != new[key]:
            result.append(("change", here, old[key], new[key]))
    return result
