# Week 7 Practice - Problem 13 - Intermediate (about 22 minutes)
# Check the examples:  python3 -m doctest p13_merging_intervals.py

"""
# Merging Intervals

An interval of numbers is written as a tuple `(low, high)` with
`low` <= `high`. It contains every number from `low` to `high`, both ends
included. Two intervals *overlap* if some number is in both of them: `(1, 3)`
and `(3, 5)` overlap, because both contain 3, and `(1, 3)` and `(4, 5)` do
not.

`merge_intervals(intervals)` takes a list of intervals in any order. It
joins the intervals that overlap, until no two intervals overlap any more,
and returns the list of the intervals that are left, ordered by their lower
ends.

For example, `(1, 3)` and `(2, 6)` are joined to `(1, 6)`. If `(5, 8)` is in
the list as well, the three become `(1, 8)`.

A hint: `sorted` returns a list of tuples in the order of their first
parts, and tuples with the same first part in the order of their second
parts. The lists of the hidden tests have at most 300 intervals.
"""


# Define your helper functions here.


def merge_intervals(intervals):
    """Return the list of the joined intervals, ordered by their lower ends.

    >>> merge_intervals([(1, 3), (8, 10), (2, 6), (15, 18)])
    [(1, 6), (8, 10), (15, 18)]
    >>> merge_intervals([(1, 3), (3, 5)])
    [(1, 5)]
    >>> merge_intervals([(4, 5), (1, 3)])
    [(1, 3), (4, 5)]
    >>> merge_intervals([])
    []
    """
    "*** YOUR CODE HERE ***"
