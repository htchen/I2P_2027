# Week 2 Practice - Problem 6 - Standard (about 10 minutes)
# Check the examples:  python3 -m doctest p06_leap_year.py

"""
# Leap Year

In the Gregorian calendar a year is a leap year if it is divisible by 4,
with one exception: a year divisible by 100 is a leap year only if it is
also divisible by 400. So 2028 and 2000 are leap years, and 2027 and 1900
are not.

Write a predicate `is_leap_year(year)` that returns `True` if `year` is a
leap year and `False` otherwise. `year` is a positive integer.

## Restrictions

- Do not use `if` statements or conditional expressions.
"""


def is_leap_year(year):
    """Return whether year is a leap year in the Gregorian calendar.

    >>> is_leap_year(2028)
    True
    >>> is_leap_year(2027)
    False
    >>> is_leap_year(1900)
    False
    >>> is_leap_year(2000)
    True
    """
    "*** YOUR CODE HERE ***"
