def split_amount(total, weights):
    s = 0
    n = 0
    for x in weights:
        s = s + x
        n = n + 1
    if n == 0 or s == 0:
        raise ValueError
    r = [0] * n
    f = [0] * n
    k = 0
    while k < n:
        t = total * weights[k]
        r[k] = t // s
        f[k] = t - r[k] * s
        k = k + 1
    q = total
    for x in r:
        q = q - x
    while q > 0:
        b = -1
        k = n - 1
        while k >= 0:
            if f[k] != -1:
                if b == -1 or not (f[k] < f[b]):
                    b = k
            k = k - 1
        r[b] = r[b] + 1
        f[b] = -1
        q = q - 1
    return r
