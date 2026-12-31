# Week 6 Practice - Problem 14 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p14_days_between_dates.py

"""
# Days between Dates

Problem 15 of Week 2 stored a calendar date in one integer. Now a date is a
value with three parts: a year, a month, and a day. Define the data type and
three operations.

- `make_date(y, m, d)` returns the date with the year `y`, the month `m`,
  and the day `d`. The arguments form a valid date of the Gregorian
  calendar. The year is 1 or more and may have more than four digits.
- `year(date)`, `month(date)`, and `day(date)` return the three parts.
- `is_before(a, b)` returns `True` if the date `a` is earlier than the date
  `b`, and `False` otherwise.
- `day_of_year(date)` returns the position of the date in its year:
  1 for 1 January, 32 for 1 February, and 365 or 366 for 31 December.
- `days_between(a, b)` returns the number of days from the date `a` to the
  date `b`, which is not earlier than `a`. From a date to the same date it
  is 0, and to the next day it is 1.

April, June, September, and November have 30 days. February has 28 days, or
29 in a leap year. Every other month has 31 days. A year is a leap year if
it is divisible by 4, except that a year divisible by 100 is a leap year
only if it is also divisible by 400.

The two dates of `days_between` may be tens of thousands of years apart, so
walking from one to the other day by day is too slow. The three operations
must work above the abstraction barrier: some of the hidden tests replace
`make_date`, `year`, `month`, and `day` by another representation.

Plan before you write. Helper functions with one job each keep this problem
readable: a leap-year test, the days of a month, the days before a year.

## Restrictions

- Respect the abstraction barrier: only `make_date`, `year`, `month`, and
  `day` may use `pair`, `first`, or `rest`.
- Do not use `datetime`.
- Do not use `calendar`.
"""


from sicp import pair, first, rest


def make_date(y, m, d):
    """Return the date with the year y, the month m, and the day d.

    >>> date = make_date(2027, 9, 13)
    >>> year(date)
    2027
    >>> month(date)
    9
    >>> day(date)
    13
    """
    "*** YOUR CODE HERE ***"


def year(date):
    """Return the year of the date."""
    "*** YOUR CODE HERE ***"


def month(date):
    """Return the month of the date, an integer from 1 to 12."""
    "*** YOUR CODE HERE ***"


def day(date):
    """Return the day of the date, an integer from 1 to 31."""
    "*** YOUR CODE HERE ***"


# Define your helper functions here.


def is_before(a, b):
    """Return True if the date a is earlier than the date b.

    >>> is_before(make_date(2027, 9, 13), make_date(2027, 12, 25))
    True
    >>> is_before(make_date(2027, 9, 13), make_date(2026, 12, 25))
    False
    """
    "*** YOUR CODE HERE ***"


def day_of_year(date):
    """Return the position of the date in its year; 1 January is day 1.

    >>> day_of_year(make_date(2027, 2, 1))
    32
    >>> day_of_year(make_date(2027, 12, 31))
    365
    >>> day_of_year(make_date(2028, 12, 31))
    366
    """
    "*** YOUR CODE HERE ***"


def days_between(a, b):
    """Return the number of days from the date a to the date b, which is not earlier.

    >>> days_between(make_date(2027, 9, 13), make_date(2027, 9, 20))
    7
    >>> days_between(make_date(2027, 12, 25), make_date(2028, 1, 1))
    7
    >>> days_between(make_date(2027, 9, 13), make_date(2028, 9, 13))
    366
    """
    "*** YOUR CODE HERE ***"
