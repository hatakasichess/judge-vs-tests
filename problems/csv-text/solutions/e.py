def parse(text):
    o = []
    r = []
    i = 0
    n = len(text)
    if n == 0:
        return o
    while True:
        s = ""
        if i < n and text[i] == '"':
            i = i + 1
            while True:
                if text[i] == '"':
                    if i + 1 < n and text[i + 1] == '"':
                        s = s + '"'
                        i = i + 2
                    else:
                        i = i + 1
                        break
                else:
                    s = s + text[i]
                    i = i + 1
        else:
            while i < n and text[i] != "," and text[i] != "\n" and text[i] != "\r":
                s = s + text[i]
                i = i + 1
        r = r + [s]
        if i < n and text[i] == ",":
            i = i + 1
        else:
            o = o + [r]
            r = []
            if i < n and text[i] == "\r":
                i = i + 1
            i = i + 1
            if i >= n:
                return o
