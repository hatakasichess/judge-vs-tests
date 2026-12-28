# Reading CSV text

Write a function `parse(text)` that returns the rows of a CSV text as a list of lists of strings.

- Fields are separated by `,`. A row ends with `\n` or `\r\n`. The end of the last row may be missing: `"a\n"` and `"a"` both
  have one row.
- A field that starts with `"` is quoted. It ends at the next single `"`. Inside it, `""` stands for one `"`, and every other
  character, also `,`, `\n` and `\r`, belongs to the field exactly as it is. The quotes around it do not belong to the field.
- Everything else is taken as it is. Spaces are kept.
- Rows may have different lengths, and a field may be empty. An empty line is a row with one empty field: `[""]`.
- The empty text has no rows: `[]`.

The text is always valid: a quoted field is closed and followed by `,`, the end of the row or the end of the text; a field that
is not quoted contains no `"`; and outside of quotes `\r` appears only right before `\n`.
