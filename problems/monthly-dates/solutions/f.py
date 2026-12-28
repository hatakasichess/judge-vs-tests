import datetime


def payments(first, months, count):
    r = []
    n = 0
    while n < count:
        y = first.year
        m = first.month
        k = n * months
        while k > 0:
            m = m + 1
            if m == 13:
                m = 1
                y = y + 1
            k = k - 1
        d = first.day
        x = None
        while x is None:
            try:
                x = datetime.date(y, m, d)
            except ValueError:
                d = d - 1
        if x.weekday() == 5 or x.weekday() == 6:
            z = x
            while z.weekday() != 4:
                z = z - datetime.timedelta(1)
            if z.month != m:
                z = x
                while z.weekday() != 0:
                    z = z + datetime.timedelta(1)
            x = z
        r = r + [x]
        n = n + 1
    return r
