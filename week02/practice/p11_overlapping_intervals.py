# Week 2 Practice - Problem 11 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p11_overlapping_intervals.py

"""
# Overlapping Intervals

The interval from `a` to `b` consists of every number `x` with
`a <= x <= b`, so both ends belong to it. Two intervals overlap if at least
one number belongs to both of them.

Define two functions. Each takes the ends of two intervals: the first runs
from `a1` to `b1`, the second from `a2` to `b2`.

- `overlaps(a1, b1, a2, b2)` returns `True` if the two intervals overlap and
  `False` otherwise.
- `overlap_length(a1, b1, a2, b2)` returns the length of the part that
  belongs to both intervals. The length is 0 if the intervals do not overlap
  or have only one number in common.

All four arguments are integers, with `a1 <= b1` and `a2 <= b2`. The two
intervals may be given in either order, and an interval may be a single
number.
"""


def overlaps(a1, b1, a2, b2):
    """Return whether the intervals a1..b1 and a2..b2 have a number in common.

    >>> overlaps(1, 5, 3, 8)
    True
    >>> overlaps(1, 2, 5, 8)
    False
    >>> overlaps(1, 3, 3, 5)
    True
    """
    "*** YOUR CODE HERE ***"


def overlap_length(a1, b1, a2, b2):
    """Return the length of the common part of the intervals a1..b1 and a2..b2.

    >>> overlap_length(1, 5, 3, 8)
    2
    >>> overlap_length(1, 2, 5, 8)
    0
    >>> overlap_length(1, 3, 3, 5)
    0
    """
    "*** YOUR CODE HERE ***"
