def finish(start, minutes, hours):
    week = [(d * 1440 + a, d * 1440 + b) for d, day in enumerate(hours) for a, b in day]
    total = sum(b - a for a, b in week)
    skipped, minutes = divmod(minutes, total)
    start += skipped * 10080
    base = start // 10080 * 10080
    while minutes:
        for a, b in week:
            begin = max(base + a, start)
            worked = min(minutes, max(0, base + b - begin))
            minutes -= worked
            if worked and not minutes:
                return begin + worked
        base += 10080
    return start
