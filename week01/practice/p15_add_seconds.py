# Week 1 Practice - Problem 15 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p15_add_seconds.py

"""
# Add Seconds to a Clock Time

A 24-hour clock time is written as one integer `hhmmss`: 23:59:59 is 235959,
00:07:30 is 730, and midnight is 0.

Write a function `add_seconds(time, delta)` that returns the clock time
`delta` seconds after `time`, in the same form. The clock starts again at
midnight after 23:59:59.

`time` is a valid clock time in this form and `delta` is a non-negative
integer, which may be longer than a day.

Plan before you write. One way: turn the clock time into a number of seconds
since midnight, add, bring the result back into one day, and turn it into a
clock time again. Each of these steps deserves a function of its own.

## Restrictions

- Do not use `str`.
"""


# Define your helper functions here.


def add_seconds(time, delta):
    """Return the clock time hhmmss that is delta seconds after time.

    >>> add_seconds(120000, 60)
    120100
    >>> add_seconds(95959, 1)
    100000
    >>> add_seconds(235959, 1)
    0
    """
    "*** YOUR CODE HERE ***"
