def compare(a, b):
    r = []
    for s in [a, b]:
        i = 0
        while i < len(s) and s[i] != "+":
            i = i + 1
        s = s[0:i]
        j = 0
        while j < len(s) and s[j] != "-":
            j = j + 1
        r.append([s[0:j].split("."), s[j + 1:].split("."), j < len(s)])
    x = r[0]
    y = r[1]
    for k in [0, 1, 2]:
        if int(x[0][k]) != int(y[0][k]):
            if int(x[0][k]) < int(y[0][k]):
                return -1
            else:
                return 1
    if x[2] == False and y[2] == False:
        return 0
    if x[2] == False:
        return 1
    if y[2] == False:
        return -1
    k = 0
    while True:
        if k == len(x[1]) and k == len(y[1]):
            return 0
        if k == len(x[1]):
            return -1
        if k == len(y[1]):
            return 1
        p = x[1][k]
        q = y[1][k]
        if p != q:
            if p.isdigit() and q.isdigit():
                if int(p) < int(q):
                    return -1
                return 1
            if p.isdigit():
                return -1
            if q.isdigit():
                return 1
            if p < q:
                return -1
            return 1
        k = k + 1
