def evaluate(text):
    t = text.replace(" ", "")
    n = []
    o = []
    r = {"+": 1, "-": 1, "*": 2, "/": 2, "~": 3, "^": 4}

    def g():
        k = o.pop()
        y = n.pop()
        if k == "~":
            n.append(0 - y)
            return
        x = n.pop()
        if k == "+":
            n.append(x + y)
        if k == "-":
            n.append(x - y)
        if k == "*":
            n.append(x * y)
        if k == "/":
            z = x // y
            if z < 0:
                if z * y != x:
                    z = z + 1
            n.append(z)
        if k == "^":
            if y < 0:
                raise ValueError
            n.append(x ** y)

    i = 0
    p = 1
    while i < len(t):
        c = t[i]
        if c in "0123456789":
            j = i
            while j < len(t) and t[j] in "0123456789":
                j = j + 1
            n.append(int(t[i:j]))
            i = j
            p = 0
            continue
        if c == "(":
            o.append(c)
            p = 1
        elif c == ")":
            while o[len(o) - 1] != "(":
                g()
            o.pop()
            p = 0
        elif p == 1:
            o.append("~")
        else:
            while len(o) > 0 and o[len(o) - 1] != "(":
                if r[o[len(o) - 1]] > r[c] or (r[o[len(o) - 1]] == r[c] and c != "^"):
                    g()
                else:
                    break
            o.append(c)
            p = 1
        i = i + 1
    while len(o) > 0:
        g()
    return n[0]
