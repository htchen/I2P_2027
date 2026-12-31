# Week 7 Practice - Problem 5 - Fundamental (about 7 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_differences.py

"""
# Fix the Differences

`differences(s)` should return the list of the differences between
neighbours in the list of numbers `s`: item `k` of the result is
`s[k + 1] - s[k]`. A list of `n` items has `n` - 1 pairs of neighbours, so
the result has `n` - 1 items, and a list with fewer than two items has no
differences at all.

The function below stops with an error for every list that is not empty,
and that is not its only mistake. Find the mistakes and repair them.
"""


def differences(s):
    """Return the list of the differences s[k + 1] - s[k] of the list s.

    >>> differences([3, 1, 4, 1, 5])
    [-2, 3, -3, 4]
    >>> differences([10, 20])
    [10]
    >>> differences([7])
    []
    """
    result = []
    for k in range(len(s)):
        result = result + [s[k] - s[k + 1]]
    return result
