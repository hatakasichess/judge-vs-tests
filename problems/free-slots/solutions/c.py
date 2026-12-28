def free_slots(day_start, day_end, bookings, min_length):
    res = []
    x = None
    m = day_start
    while m <= day_end:
        o = False
        if m == day_end:
            o = True
        else:
            for bk in bookings:
                if bk[0] <= m:
                    if m < bk[1]:
                        o = True
        if o == True:
            if x != None:
                if not (m - x < min_length):
                    res = res + [(x, m)]
                x = None
        else:
            if x == None:
                x = m
        m = m + 1
    return res
