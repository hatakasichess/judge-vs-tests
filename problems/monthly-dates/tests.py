"""Deterministic tests for payments. Every test takes the solution module."""
import random
from datetime import date, timedelta


def oracle(first, months, count):
    """Walks over the calendar day by day."""
    result = []
    for i in range(count):
        # The first day of the month that is wanted.
        day = first.replace(day=1)
        for _ in range(i * months):
            day += timedelta(days=31)
            day = day.replace(day=1)
        month = day.month
        while day.day < first.day and (day + timedelta(days=1)).month == month:
            day += timedelta(days=1)
        before = after = day
        while before.weekday() > 4:
            before -= timedelta(days=1)
        while after.weekday() > 4:
            after += timedelta(days=1)
        result.append(before if before.month == month else after)
    return result


def check(module, first, months, count, expected):
    got = module.payments(first, months, count)
    assert got == expected, f"payments({first}, {months}, {count}) = {[str(d) for d in got]}, expected {[str(d) for d in expected]}"


def test_nothing_to_pay(module):
    check(module, date(2026, 1, 15), 1, 0, [])


def test_middle_of_month(module):
    check(module, date(2026, 1, 15), 1, 4, [date(2026, 1, 15), date(2026, 2, 13), date(2026, 3, 13), date(2026, 4, 15)])


def test_end_of_month(module):
    check(module, date(2028, 1, 31), 1, 4, [date(2028, 1, 31), date(2028, 2, 29), date(2028, 3, 31), date(2028, 4, 28)])


def test_leap_day(module):
    check(module, date(2028, 2, 29), 12, 3, [date(2028, 2, 29), date(2029, 2, 28), date(2030, 2, 28)])


def test_weekend(module):
    check(module, date(2026, 8, 8), 1, 1, [date(2026, 8, 7)])
    check(module, date(2026, 8, 9), 1, 1, [date(2026, 8, 7)])


def test_weekend_at_the_start_of_a_month(module):
    check(module, date(2026, 8, 1), 1, 1, [date(2026, 8, 3)])
    check(module, date(2026, 8, 2), 1, 1, [date(2026, 8, 3)])


def test_random_dates(module):
    rng = random.Random(6)
    for _ in range(300):
        first = date(2020, 1, 1) + timedelta(days=rng.randrange(4000))
        if rng.random() < 0.5:
            first = first.replace(day=rng.choice([1, 2, 28]))
        months, count = rng.choice([1, 1, 2, 3, 6, 12]), rng.randint(1, 8)
        check(module, first, months, count, oracle(first, months, count))
