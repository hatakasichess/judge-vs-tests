def wrap(text, width):
    lines = []
    line = []
    for word in text.split():
        if line and len(" ".join(line)) + 1 + len(word) > width:
            lines.append(line)
            line = []
        while len(word) > width:
            lines.append([word[:width]])
            word = word[width:]
        line.append(word)
    if line:
        lines.append(line)
    return [stretch(words, width) for words in lines[:-1]] + [" ".join(words) for words in lines[-1:]]


def stretch(words, width):
    if len(words) == 1:
        return words[0]
    gaps = len(words) - 1
    spaces = width - sum(map(len, words))
    result = ""
    for i, word in enumerate(words[:-1]):
        result += word + " " * (spaces // gaps + (gaps - i <= spaces % gaps))
    return result + words[-1]
