def order(tasks):
    n = []
    for a in tasks:
        if a not in n:
            n = n + [a]
        for b in tasks[a]:
            if b not in n:
                n = n + [b]
    r = []
    while len(r) != len(n):
        m = None
        for a in n:
            if a in r:
                continue
            k = 0
            if a in tasks:
                for b in tasks[a]:
                    if b not in r:
                        k = 1
            if k == 0:
                if m == None:
                    m = a
                else:
                    if a < m:
                        m = a
        if m == None:
            raise ValueError
        r = r + [m]
    return r
