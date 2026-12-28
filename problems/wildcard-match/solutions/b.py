def matches(pattern, name):
    p = pattern
    s = name
    if p == "":
        return s == ""
    if p[0] == "*":
        if len(p) > 1 and p[1] == "*":
            if matches(p[2:], s):
                return True
            if s == "":
                return False
            return matches(p, s[1:])
        if matches(p[1:], s):
            return True
        if s == "" or s[0] == "/":
            return False
        return matches(p, s[1:])
    if s == "":
        return False
    if p[0] == "?":
        if s[0] == "/":
            return False
        return matches(p[1:], s[1:])
    if p[0] == "[":
        e = 0
        while p[e] != "]":
            e = e + 1
        j = 1
        n = False
        if p[1] == "!":
            n = True
            j = 2
        f = False
        while j < e:
            if p[j + 1] == "-":
                if ord(p[j]) <= ord(s[0]) and ord(s[0]) <= ord(p[j + 2]):
                    f = True
                j = j + 3
            else:
                if p[j] == s[0]:
                    f = True
                j = j + 1
        if n:
            if f or s[0] == "/":
                return False
        else:
            if not f:
                return False
        return matches(p[e + 1:], s[1:])
    if p[0] == "\\":
        if p[1] != s[0]:
            return False
        return matches(p[2:], s[1:])
    if p[0] != s[0]:
        return False
    return matches(p[1:], s[1:])
