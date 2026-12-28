def finish(start, minutes, hours):
    if minutes == 0:
        return start
    week = [(d * 1440 + a, d * 1440 + b) for d, day in enumerate(hours) for a, b in day]
    total = sum(b - a for a, b in week)
    skipped, minutes = (minutes - 1) // total, (minutes - 1) % total + 1
    start += skipped * 10080
    base = start // 10080 * 10080
    while True:
        for a, b in week:
            begin = max(base + a, start)
            worked = min(minutes, max(0, base + b - begin))
            minutes -= worked
            if minutes == 0:
                return begin + worked
        base += 10080
