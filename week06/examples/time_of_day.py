"""Week 6 example: one data type, two representations.

A time of day, such as 09:50, is stored in two ways in this file: as a pair
of hours and minutes, and as one integer, the minutes since midnight. The
functions above the barrier are written once. They give the same answers
with both representations.

Run this file:    python3 time_of_day.py
The file sicp.py must be in the same folder.

The two halves of the output are equal except for one line. Find the line,
and say why it has to differ.
"""

from sicp import pair, first, rest


# ---------------------------------------------------------------------------
# Representation A: a pair of hours and minutes.
# ---------------------------------------------------------------------------

def make_time_a(h, m):
    """Return the time of day h:m, for 0 <= h < 24 and 0 <= m < 60."""
    return pair(h, m)


def hours_a(t):
    """Return the hours of the time of day t."""
    return first(t)


def minutes_a(t):
    """Return the minutes of the time of day t."""
    return rest(t)


# ---------------------------------------------------------------------------
# Representation B: one integer, the number of minutes since midnight.
# ---------------------------------------------------------------------------

def make_time_b(h, m):
    """Return the time of day h:m, for 0 <= h < 24 and 0 <= m < 60."""
    return h * 60 + m


def hours_b(t):
    """Return the hours of the time of day t."""
    return t // 60


def minutes_b(t):
    """Return the minutes of the time of day t."""
    return t % 60


# ---------------------------------------------------------------------------
# The barrier. The rest of the program uses these three names. Which
# representation stands behind them is decided in this one line.
# ---------------------------------------------------------------------------

make_time, hours, minutes = make_time_a, hours_a, minutes_a


# ---------------------------------------------------------------------------
# Above the barrier: written once, for every representation.
# ---------------------------------------------------------------------------

def print_time(t):
    """Print the time of day t with two digits for each part.

    >>> print_time(make_time(9, 5))
    09:05
    >>> print_time(make_time(23, 59))
    23:59
    """
    h, m = hours(t), minutes(t)
    print(h // 10, h % 10, ":", m // 10, m % 10, sep="")


def add_minutes(t, k):
    """Return the time of day that comes k minutes after t, for k >= 0.

    >>> print_time(add_minutes(make_time(9, 50), 135))
    12:05
    >>> print_time(add_minutes(make_time(23, 30), 45))
    00:15
    """
    total = hours(t) * 60 + minutes(t) + k
    return make_time(total // 60 % 24, total % 60)


def is_earlier(t, u):
    """Return True if the time of day t is earlier than u.

    >>> is_earlier(make_time(9, 50), make_time(12, 5))
    True
    >>> is_earlier(make_time(12, 5), make_time(12, 5))
    False
    """
    return hours(t) * 60 + minutes(t) < hours(u) * 60 + minutes(u)


def minutes_between(t, u):
    """Return the number of minutes from the time of day t to the later time u.

    A variation: one more operation that needs no knowledge of the
    representation.

    >>> minutes_between(make_time(9, 50), make_time(12, 5))
    135
    """
    return (hours(u) - hours(t)) * 60 + minutes(u) - minutes(t)


def show_time(label, t):
    """Print a label and the time of day t on one line."""
    h, m = hours(t), minutes(t)
    print(label, h // 10, h % 10, ":", m // 10, m % 10, sep="")


def timetable():
    """Print the times of a lecture with three hours of 50 minutes."""
    start = make_time(9, 0)
    hour = 1
    while hour <= 3:
        end = add_minutes(start, 50)
        print("  hour ", hour, ":", sep="")
        show_time("    from ", start)
        show_time("    to   ", end)
        start, hour = add_minutes(end, 10), hour + 1
    lunch = make_time(12, 0)
    print("  the lecture ends before 12:00:", is_earlier(end, lunch))
    print("  minutes from the end to 12:00:", minutes_between(end, lunch))
    show_time("  45 minutes after 23:30 it is ", add_minutes(make_time(23, 30), 45))
    print("  the value that stands for 09:50:", make_time(9, 50))


print("Representation A: a pair of hours and minutes")
timetable()

make_time, hours, minutes = make_time_b, hours_b, minutes_b

print()
print("Representation B: minutes since midnight")
timetable()
