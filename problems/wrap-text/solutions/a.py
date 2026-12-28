def wrap(text, width):
    """Break a text into lines and stretch all but the last one to `width`."""
    lines = []  # Every line is a list of words.
    line = []

    for word in text.split():
        # The letters of the line, one space after each of its words, and the new
        # word.
        if sum(map(len, line)) + len(line) + len(word) > width:
            # Close the current line. A word that is too long can be the first
            # one of the text, and then there is nothing to close.
            if line:
                lines.append(line)
                line = []

        # Cut off full pieces while the word is too long. What is left has at
        # least one character and is treated like any other word.
        while len(word) > width:
            lines.append([word[:width]])
            word = word[width:]
        line.append(word)

    # The last line is not stretched.
    return [_stretch(line, width) for line in lines] + ([" ".join(line)] if line else [])


def _stretch(words, width):
    # Without a gap there is no place for spaces.
    if len(words) == 1:
        return words[0]

    spaces, extra = divmod(width - sum(map(len, words)), len(words) - 1)
    # The first `extra` gaps get one space more.
    result = words[0]
    for i, word in enumerate(words[1:]):
        result += " " * (spaces + (i < extra)) + word
    return result
