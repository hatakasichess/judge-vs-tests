def changes(old, new):
    """List the differences between two nested dictionaries, sorted by path."""
    result = []
    _collect(old, new, (), result)
    return result


def _collect(old, new, path, result):
    # Going through the keys in order gives the right order of paths: everything
    # inside of a key comes before the next key.
    for key in sorted(old.keys() | new.keys()):
        here = path + (key,)
        # Ask for the key and not for the value, because None is a value too.
        if key not in old:
            result.append(("add", here, new[key]))
        elif key not in new:
            result.append(("remove", here, old[key]))
        elif isinstance(old[key], dict) and isinstance(new[key], dict):
            _collect(old[key], new[key], here, result)
        elif not _same(old[key], new[key]):
            result.append(("change", here, old[key], new[key]))


def _same(a, b):
    # In Python 1 == 1.0 == True, so the types have to be compared as well.
    if type(a) is not type(b):
        return False
    # == on lists and dictionaries has the same problem with what is inside, so
    # go through the content.
    if isinstance(a, list):
        return len(a) == len(b) and all(map(_same, a, b))
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(_same(a[key], b[key]) for key in a)
    return a == b
