# Week 1 Practice - Problem 1 - Fundamental (about 5 minutes)
# Check the examples:  python3 -m doctest p01_total_seconds.py

"""
# Total Seconds

A length of time is given as a number of hours, minutes, and seconds.
Write a function `total_seconds(hours, minutes, seconds)` that returns the
same length of time as a single number of seconds.

All three arguments are non-negative integers. They are not limited to the
usual clock ranges: `total_seconds(0, 90, 0)` means ninety minutes.
"""


def total_seconds(hours, minutes, seconds):
    """Return the number of seconds in the given hours, minutes, and seconds.

    >>> total_seconds(0, 0, 45)
    45
    >>> total_seconds(0, 2, 5)
    125
    >>> total_seconds(1, 1, 1)
    3661
    """
    "*** YOUR CODE HERE ***"
