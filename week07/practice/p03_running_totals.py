# Week 7 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_running_totals.py

"""
# Running Totals

Write two functions that walk through a list of numbers. A `for` statement
is the natural tool for both. Neither function changes `s`.

- `running_totals(s)` returns the list of the running totals of `s`: item
  `k` of the result is the sum of the items of `s` from position 0 up to and
  including position `k`. The result has as many items as `s`.
- `count_above(s, limit)` returns the number of items of `s` that are larger
  than `limit`.
"""


def running_totals(s):
    """Return the list of the sums of the first 1, 2, 3, ... items of the list s.

    >>> running_totals([3, 1, 4, 1, 5])
    [3, 4, 8, 9, 14]
    >>> running_totals([10])
    [10]
    >>> running_totals([])
    []
    """
    "*** YOUR CODE HERE ***"


def count_above(s, limit):
    """Return the number of items of the list s that are larger than limit.

    >>> count_above([3, 1, 4, 1, 5], 2)
    3
    >>> count_above([3, 1, 4, 1, 5], 5)
    0
    """
    "*** YOUR CODE HERE ***"
