# Week 2 Practice - Problem 15 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p15_next_day.py

"""
# Next Day

A calendar date is written as one integer `yyyymmdd`: 14 March 2027 is
20270314. Write a function `next_day(date)` that returns the date of the
following day, in the same form.

`date` is a valid date of the Gregorian calendar. April, June, September,
and November have 30 days. February has 28 days, or 29 in a leap year. Every
other month has 31 days. A year is a leap year if it is divisible by 4,
except that a year divisible by 100 is a leap year only if it is also
divisible by 400.

The year is 1 or more and may have more than four digits: 123450101 is
1 January of the year 12345.

Plan before you write. Small helper functions and predicates, each with one
job, keep the case analysis readable.

## Restrictions

- Do not use `str`.
- Do not use `datetime`.
- Do not use `calendar`.
"""


# Define your helper functions here.


def next_day(date):
    """Return the day after date; both are integers of the form yyyymmdd.

    >>> next_day(20270314)
    20270315
    >>> next_day(20270131)
    20270201
    >>> next_day(20271231)
    20280101
    >>> next_day(20280228)
    20280229
    """
    "*** YOUR CODE HERE ***"
