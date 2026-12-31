# Week 6 Practice - Problem 4 - Fundamental (about 10 minutes)
# Check the examples:  python3 -m doctest p04_durations.py

"""
# Durations

A duration is a length of time in minutes and seconds, such as the 3:45 of a
song. Define a data type for durations.

- `make_duration(m, s)` returns the duration of `m` minutes and `s` seconds.
  Both arguments are non-negative integers, and `s` may be 60 or more:
  `make_duration(1, 75)` is the duration 2:15.
- `duration_minutes(d)` returns the number of full minutes in the duration
  `d`.
- `duration_seconds(d)` returns the seconds that remain after the full
  minutes: an integer from 0 to 59.
- `total_seconds(d)` returns the whole duration `d` in seconds.
- `add_durations(d, e)` returns the duration that is as long as `d` and `e`
  together.

How a duration is stored is your decision. `total_seconds` and
`add_durations` must work above the abstraction barrier: they use the
constructor and the two selectors and do not know how a duration is stored.
Some of the hidden tests replace your constructor and selectors by functions
that store a duration in another way, and then call those two functions.

## Restrictions

- Respect the abstraction barrier: only `make_duration`, `duration_minutes`,
  and `duration_seconds` may use `pair`, `first`, or `rest`.
"""


from sicp import pair, first, rest


def make_duration(m, s):
    """Return the duration of m minutes and s seconds, for integers m, s >= 0.

    >>> d = make_duration(1, 75)
    >>> duration_minutes(d)
    2
    >>> duration_seconds(d)
    15
    """
    "*** YOUR CODE HERE ***"


def duration_minutes(d):
    """Return the number of full minutes in the duration d."""
    "*** YOUR CODE HERE ***"


def duration_seconds(d):
    """Return the seconds of the duration d that remain after the full minutes."""
    "*** YOUR CODE HERE ***"


def total_seconds(d):
    """Return the duration d in seconds.

    >>> total_seconds(make_duration(3, 45))
    225
    """
    "*** YOUR CODE HERE ***"


def add_durations(d, e):
    """Return the duration that is as long as the durations d and e together.

    >>> total = add_durations(make_duration(3, 45), make_duration(4, 30))
    >>> duration_minutes(total)
    8
    >>> duration_seconds(total)
    15
    """
    "*** YOUR CODE HERE ***"
