def compare(a, b):
    """Order two versions: -1 if a comes first, 1 if b comes first, else 0."""
    numbers_a, preview_a = _parse(a)
    numbers_b, preview_b = _parse(b)

    # Lists are compared from left to right, just as the rules ask.
    if numbers_a != numbers_b:
        return -1 if numbers_a < numbers_b else 1

    # Equal numbers: a version without a preview part is the finished one and
    # comes last. If neither has one, this gives 0.
    if not preview_a or not preview_b:
        return bool(preview_b) - bool(preview_a)

    # The first pair of identifiers that differs decides.
    for left, right in zip(preview_a, preview_b):
        if left != right:
            return -1 if _rank(left) < _rank(right) else 1

    # zip() stops at the shorter list, so all pairs were equal up to here and
    # only the number of identifiers is left.
    return (len(preview_a) > len(preview_b)) - (len(preview_a) < len(preview_b))


def _parse(version):
    # Cut off the build part first. It may contain a "-" itself, which must not
    # be taken for the start of the preview part.
    version = version.partition("+")[0]
    numbers, _, preview = version.partition("-")
    # "".split(".") would give one empty identifier, so check for it.
    return [int(n) for n in numbers.split(".")], preview.split(".") if preview else []


def _rank(identifier):
    # Digits only: compared as a number, and before everything else. The first
    # part of the tuple keeps numbers and text from being compared.
    if identifier.isdigit():
        return 0, int(identifier), ""
    return 1, 0, identifier
