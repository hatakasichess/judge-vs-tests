def blocks(first, last):
    r = []
    a = first
    while True:
        s = 1
        while True:
            t = s + s
            if a // t * t != a:
                break
            if a + t - 1 > last:
                break
            s = t
        r = r + [(a, s)]
        if a + s - 1 == last:
            return r
        a = a + s
