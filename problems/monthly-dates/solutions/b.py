from calendar import monthrange
from datetime import date, timedelta


def payments(first, months, count):
    """Return the dates of `count` payments, one every `months` months."""
    return [_move_from_weekend(_add_months(first, i * months)) for i in range(count)]


def _add_months(day, months):
    # Count months from year 0, so that the change of the year needs no special
    # case.
    year, month = divmod(day.year * 12 + day.month - 1 + months, 12)
    month += 1
    # Always start from the day of the first payment. A short month then shortens
    # only its own payment, and the next one is back on the old day.
    last_day = monthrange(year, month)[1]
    return date(year, month, min(day.day, last_day))


def _move_from_weekend(day):
    # Monday is 0, so Saturday is 5 and Sunday is 6.
    if day.weekday() < 5:
        return day

    # The Friday before is one day before Saturday and two days before Sunday.
    friday = day - timedelta(days=day.weekday() - 4)

    # At the start of a month that Friday can be in the month before. Then take
    # the Monday, which is three days after the Friday.
    if friday.month != day.month:
        return friday + timedelta(days=3)
    return friday
