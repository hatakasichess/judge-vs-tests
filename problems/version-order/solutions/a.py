def compare(a, b):
    def key(version):
        version = version.split("+")[0]
        numbers, _, preview = version.partition("-")
        identifiers = preview.split(".") if preview else []
        return numbers.split("."), not preview, identifiers

    if key(a) == key(b):
        return 0
    return -1 if key(a) < key(b) else 1
