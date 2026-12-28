def changes(old, new):
    def q(a, b):
        if type(a) != type(b):
            return 0
        if type(a) == list:
            if len(a) != len(b):
                return 0
            i = 0
            while i < len(a):
                if q(a[i], b[i]) == 0:
                    return 0
                i = i + 1
            return 1
        if type(a) == dict:
            for k in a:
                if k not in b:
                    return 0
                if q(a[k], b[k]) == 0:
                    return 0
            if len(a) != len(b):
                return 0
            return 1
        if a == b:
            return 1
        return 0

    r = []
    s = [((), old, new)]
    while len(s) > 0:
        p, a, b = s[0]
        s = s[1:]
        for k in list(a) + [x for x in b if x not in a]:
            if k in a and k in b:
                if type(a[k]) == dict and type(b[k]) == dict:
                    s = s + [(p + (k,), a[k], b[k])]
                else:
                    if q(a[k], b[k]) == 0:
                        r = r + [("change", p + (k,), a[k], b[k])]
            else:
                if k in a:
                    r = r + [("remove", p + (k,), a[k])]
                else:
                    r = r + [("add", p + (k,), b[k])]
    r.sort(key=lambda t: t[1])
    return r
