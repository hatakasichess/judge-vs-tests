def finish(start, minutes, hours):
    t = 0
    for d in hours:
        for h in d:
            t = t + h[1] - h[0]
    w = 0
    while minutes > t:
        minutes = minutes - t
        w = w + 1
    if minutes == 0:
        return start
    x = start
    while True:
        d = x // 1440 % 7
        m = x % 1440
        o = 0
        for h in hours[d]:
            if h[0] <= m:
                if m < h[1]:
                    o = 1
        x = x + 1
        if o == 1:
            minutes = minutes - 1
        if minutes == 0:
            return x + w * 10080
