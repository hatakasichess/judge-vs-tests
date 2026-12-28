def parse(text):
    """Return the rows of a CSV text as lists of strings."""
    # Rows may end with "\r\n" or "\n". Turn the first into the second, so that
    # the loop below has to know only one kind of line end.
    text = text.replace("\r\n", "\n")

    # The end of the last row may be missing. Add it, so that every row, also
    # the last one, is finished at the same place in the loop. The empty text
    # has no rows and stays empty.
    if text and not _ends_with_row_end(text):
        text += "\n"

    rows = []
    row = []
    field = []
    quoted = False
    i = 0
    while i < len(text):
        char = text[i]
        if quoted:
            if char != '"':
                # Commas and line ends have no meaning here.
                field.append(char)
            elif text[i + 1] == '"':
                # Two quotes stand for one. Skip the second.
                field.append('"')
                i += 1
            else:
                quoted = False
        elif char == '"':
            quoted = True
        elif char in ",\n":
            # The field is complete, even if it is empty.
            row.append("".join(field))
            field = []
            if char == "\n":
                rows.append(row)
                row = []
        else:
            field.append(char)
        i += 1
    return rows


def _ends_with_row_end(text):
    # A "\n" in a quoted field at the end of the text is followed by the closing
    # quote, so a "\n" as the last character always ends a row.
    return text.endswith("\n")
