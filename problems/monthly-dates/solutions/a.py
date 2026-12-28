from datetime import timedelta


def payments(first, months, count):
    result = []
    for i in range(count):
        day = first + timedelta(days=30 * months * i)
        while day.weekday() >= 5:
            day -= timedelta(days=1)
        result.append(day)
    return result
