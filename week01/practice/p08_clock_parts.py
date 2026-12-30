# Week 1 Practice - Problem 8 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p08_clock_parts.py

"""
# Clock Parts

A digital clock stores the time of day as the number of seconds since
midnight, an integer `t` with 0 <= t < 86400. Define three functions that
give the numbers the clock displays.

- `hours_part(t)` returns the hours, from 0 to 23.
- `minutes_part(t)` returns the minutes, from 0 to 59.
- `seconds_part(t)` returns the seconds, from 0 to 59.

For example, 3725 seconds after midnight the clock shows 1:02:05.
"""


def hours_part(t):
    """Return the hours shown t seconds after midnight.

    >>> hours_part(3725)
    1
    >>> hours_part(86399)
    23
    """
    "*** YOUR CODE HERE ***"


def minutes_part(t):
    """Return the minutes shown t seconds after midnight.

    >>> minutes_part(3725)
    2
    >>> minutes_part(86399)
    59
    """
    "*** YOUR CODE HERE ***"


def seconds_part(t):
    """Return the seconds shown t seconds after midnight.

    >>> seconds_part(3725)
    5
    >>> seconds_part(86399)
    59
    """
    "*** YOUR CODE HERE ***"
