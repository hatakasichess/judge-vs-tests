from calendar import monthrange
from datetime import date, timedelta


def payments(first, months, count):
    result = []
    for i in range(count):
        year, month = divmod(first.year * 12 + first.month - 1 + i * months, 12)
        planned = date(year, month + 1, min(first.day, monthrange(year, month + 1)[1]))
        day = planned
        if day.weekday() >= 5:
            day -= timedelta(days=day.weekday() - 4)
            if day.month != planned.month:
                day += timedelta(days=3)
        result.append(day)
    return result
