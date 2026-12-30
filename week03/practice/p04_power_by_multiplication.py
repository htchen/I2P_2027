# Week 3 Practice - Problem 4 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p04_power_by_multiplication.py

"""
# Power by Repeated Multiplication

Write a function `power(b, n)` that returns `b` raised to the power `n`: the
product of `n` factors that are all equal to `b`.

`b` is any number, and `n` is a non-negative integer. A product of no factors
is 1, so `power(b, 0)` is 1 for every `b`.

## Restrictions

- Do not use the `**` operator.
- Do not use `pow`.
- Do not use recursion; no function may call itself.
- Do not import anything.
"""


def power(b, n):
    """Return b raised to the power n, for a non-negative integer n.

    >>> power(2, 10)
    1024
    >>> power(-2, 3)
    -8
    >>> power(3, 0)
    1
    """
    "*** YOUR CODE HERE ***"
