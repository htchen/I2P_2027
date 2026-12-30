# Week 2 Practice - Problem 4 - Fundamental (about 6 minutes)
# Check the examples:  python3 -m doctest p04_in_range.py

"""
# In Range

Write a predicate `in_range(x, low, high)` that returns `True` if the number
`x` lies between `low` and `high`, and `False` otherwise. Both ends belong to
the range: `in_range(1, 1, 10)` and `in_range(10, 1, 10)` are true.

The arguments are numbers, and `low` is not larger than `high`.

## Restrictions

- Do not use `if` statements or conditional expressions.
"""


def in_range(x, low, high):
    """Return whether x is at least low and at most high.

    >>> in_range(5, 1, 10)
    True
    >>> in_range(11, 1, 10)
    False
    >>> in_range(10, 1, 10)
    True
    """
    "*** YOUR CODE HERE ***"
