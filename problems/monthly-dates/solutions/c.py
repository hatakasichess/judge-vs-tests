from calendar import monthrange
from datetime import date, timedelta


def payments(first, months, count):
    result = []
    planned = first
    for _ in range(count):
        day = planned
        if day.weekday() >= 5:
            day -= timedelta(days=day.weekday() - 4)
            if day.month != planned.month:
                day += timedelta(days=3)
        result.append(day)
        year, month = divmod(planned.year * 12 + planned.month - 1 + months, 12)
        planned = date(year, month + 1, min(planned.day, monthrange(year, month + 1)[1]))
    return result
