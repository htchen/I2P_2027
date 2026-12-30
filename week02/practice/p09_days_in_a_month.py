# Week 2 Practice - Problem 9 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p09_days_in_a_month.py

"""
# Days in a Month

Define two functions.

- `is_leap_year(year)` returns `True` if `year` is a leap year and `False`
  otherwise. A year is a leap year if it is divisible by 4, except that a
  year divisible by 100 is a leap year only if it is also divisible by 400.
- `days_in_month(year, month)` returns the number of days of the given month
  in the given year. It must call `is_leap_year`.

`year` is a positive integer, and `month` is an integer from 1 (January) to
12 (December). April, June, September, and November have 30 days. February
has 28 days, or 29 in a leap year. Every other month has 31 days.

## Restrictions

- Your solution must use `is_leap_year`.
"""


def is_leap_year(year):
    """Return whether year is a leap year in the Gregorian calendar.

    >>> is_leap_year(2028)
    True
    >>> is_leap_year(1900)
    False
    """
    "*** YOUR CODE HERE ***"


def days_in_month(year, month):
    """Return the number of days of the given month in the given year.

    >>> days_in_month(2027, 1)
    31
    >>> days_in_month(2027, 4)
    30
    >>> days_in_month(2027, 2)
    28
    >>> days_in_month(2028, 2)
    29
    """
    "*** YOUR CODE HERE ***"
