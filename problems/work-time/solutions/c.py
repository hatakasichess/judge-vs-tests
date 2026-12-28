def finish(start, minutes, hours):
    day, now = divmod(start, 1440)
    while minutes > 0:
        for opening, closing in hours[day % 7][:1]:
            now = max(now, opening)
            worked = min(minutes, closing - now)
            minutes -= worked
            now += worked
        if minutes > 0:
            day += 1
            now = 0
    return day * 1440 + now
