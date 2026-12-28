import re

# One field and what comes after it. A quoted field is tried first: it consists
# of pairs of quotes and of everything that is not a quote.
FIELD = re.compile(r'(?:"((?:""|[^"])*)"|([^",\r\n]*))(,|\r?\n|$)')


def parse(text):
    """Return the rows of a CSV text as lists of strings."""
    rows = []
    row = []
    position = 0

    # The empty text has no rows. For any other text, a new row begins only if
    # there is something left, so a line end at the very end adds nothing.
    while position < len(text):
        match = FIELD.match(text, position)
        quoted, simple, end = match.groups()

        # Group 1 is None if the field is not quoted, and "" if it is quoted
        # but empty.
        row.append(simple if quoted is None else quoted.replace('""', '"'))
        position = match.end()

        if end == ",":
            # A comma always has a field after it. At the end of the text the
            # loop would stop before it, so add the empty field here.
            if position == len(text):
                row.append("")
                rows.append(row)
        else:
            rows.append(row)
            row = []

    return rows
