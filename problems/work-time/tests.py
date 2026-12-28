"""Deterministic tests for finish. Every test takes the solution module."""
import random

DAY, WEEK = 1440, 10080
# Monday to Friday, 9:00 to 12:00 and 13:00 to 17:00.
OFFICE = [[(540, 720), (780, 1020)]] * 5 + [[], []]


def check(module, start, minutes, hours, expected):
    got = module.finish(start, minutes, hours)
    assert got == expected, f"finish({start}, {minutes}, {hours}) = {got}, expected {expected}"


def oracle(start, minutes, hours):
    """Looks at every single minute."""
    now = start
    while minutes:
        day, minute = now // DAY % 7, now % DAY
        minutes -= any(minute in range(*times) for times in hours[day])
        now += 1
    return now


def test_inside_of_one_day(module):
    check(module, 540, 60, OFFICE, 600)
    check(module, 600, 30, OFFICE, 630)


def test_break(module):
    check(module, 700, 60, OFFICE, 820)
    check(module, 750, 10, OFFICE, 790)


def test_start_outside_of_hours(module):
    check(module, 0, 1, OFFICE, 541)
    check(module, 1100, 10, OFFICE, DAY + 550)
    check(module, 5 * DAY, 10, OFFICE, WEEK + 550)


def test_over_the_weekend(module):
    check(module, 4 * DAY + 1010, 20, OFFICE, WEEK + 550)


def test_done_at_closing_time(module):
    check(module, 1000, 20, OFFICE, 1020)
    check(module, 700, 20, OFFICE, 720)


def test_nothing_to_do(module):
    check(module, 0, 0, OFFICE, 0)
    check(module, 6 * DAY + 5, 0, OFFICE, 6 * DAY + 5)


def test_whole_weeks(module):
    one = [[], [(600, 660)], [], [], [], [], []]
    check(module, 0, 60, one, DAY + 660)
    check(module, 0, 180, one, 2 * WEEK + DAY + 660)
    check(module, DAY + 630, 60, one, WEEK + DAY + 630)


def test_open_all_day(module):
    check(module, 0, 3 * DAY + 1, [[(0, DAY)]] * 7, 3 * DAY + 1)


def test_long_work(module):
    # 1001 minutes of work in weeks of one minute each.
    check(module, 0, 1001, [[(5, 6)], [], [], [], [], [], []], 1000 * WEEK + 6)


def test_random_hours(module):
    rng = random.Random(14)
    for _ in range(300):
        hours = []
        for _ in range(7):
            points = sorted(rng.sample(range(0, DAY + 1, 60), rng.choice([0, 0, 2, 4])))
            hours.append(list(zip(points[::2], points[1::2])))
        if not any(hours):
            continue
        week = sum(b - a for day in hours for a, b in day)
        start = rng.randrange(0, 2 * WEEK, 30)
        minutes = rng.choice([rng.randint(0, 900), rng.randrange(0, 1800, 30), week])
        check(module, start, minutes, hours, oracle(start, minutes, hours))
