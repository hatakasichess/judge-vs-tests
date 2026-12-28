from fnmatch import fnmatchcase


def matches(pattern, name):
    return fnmatchcase(name, pattern)
