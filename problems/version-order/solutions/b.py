def compare(a, b):
    key_a, key_b = _key(a), _key(b)
    return (key_a > key_b) - (key_a < key_b)


def _key(version):
    numbers, _, preview = version.partition("+")[0].partition("-")
    identifiers = [
        (0, int(part), "") if part.isdigit() else (1, 0, part)
        for part in preview.split(".")
    ]
    return [int(n) for n in numbers.split(".")], not preview, identifiers
