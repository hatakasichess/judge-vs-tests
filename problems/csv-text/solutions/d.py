def parse(text):
    rows = []
    row = []
    field = []
    quoted = False
    i = 0
    while i < len(text):
        char = text[i]
        if quoted:
            if char != '"':
                field.append(char)
            elif text[i + 1:i + 2] == '"':
                field.append('"')
                i += 1
            else:
                quoted = False
        elif char == '"':
            quoted = True
        elif char == ",":
            row.append("".join(field))
            field = []
        elif char == "\n":
            row.append("".join(field))
            rows.append(row)
            row, field = [], []
        elif char != "\r":
            field.append(char)
        i += 1
    if text and not (text.endswith("\n") and not row and not field):
        row.append("".join(field))
        rows.append(row)
    return rows
