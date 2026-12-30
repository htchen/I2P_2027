# Week 2 Practice - Problem 8 - Standard (about 10 minutes)
# Check the examples:  python3 -m doctest p08_guarded_ratio.py

"""
# Guarded Ratio

Write a predicate `ratio_exceeds(a, b, limit)` that returns `True` if the
ratio `a / b` is greater than `limit`, and `False` otherwise.

The arguments are numbers. When `b` is zero there is no ratio: the function
then returns `False`, and it must not stop with an error.

## Restrictions

- Do not use `if` statements or conditional expressions.
"""


def ratio_exceeds(a, b, limit):
    """Return whether a / b is greater than limit; False if b is zero.

    >>> ratio_exceeds(10, 2, 4)
    True
    >>> ratio_exceeds(10, 2, 5)
    False
    >>> ratio_exceeds(10, 0, 5)
    False
    """
    "*** YOUR CODE HERE ***"
