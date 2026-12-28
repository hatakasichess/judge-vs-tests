def wrap(text, width):
    w = []
    c = ""
    for x in text + " ":
        if x.isspace():
            if c != "":
                w = w + [c]
            c = ""
        else:
            c = c + x
    o = []
    l = []
    for x in w:
        n = 0
        for y in l:
            n = n + len(y) + 1
        if len(x) > width:
            if l != []:
                o = o + [l]
            l = []
            while len(x) > width:
                o = o + [[x[0:width]]]
                x = x[width:len(x)]
            l = [x]
        else:
            if n + len(x) <= width:
                l = l + [x]
            else:
                o = o + [l]
                l = [x]
    if l == []:
        return []
    r = []
    for q in o:
        g = []
        for y in q:
            g = g + [y]
        if len(g) > 1:
            i = 0
            while True:
                n = 0
                for y in g:
                    n = n + len(y)
                if n == width:
                    break
                g[i] = g[i] + " "
                i = i + 1
                if i == len(g) - 1:
                    i = 0
        r = r + ["".join(g)]
    s = l[0]
    for y in l[1:]:
        s = s + " " + y
    return r + [s]
