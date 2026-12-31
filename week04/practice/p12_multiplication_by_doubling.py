# Week 4 Practice - Problem 12 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p12_multiplication_by_doubling.py

"""
# Multiplication by Doubling

Suppose that a machine can add, and that it can double a number and halve an
even number, but that it cannot multiply. It can still compute a product
quickly, in the way in which `fast_expt` computes a power:

- `a` times 0 is 0;
- if `b` is even, `a` times `b` is the double of `a` times half of `b`;
- if `b` is odd, `a` times `b` is `a` plus `a` times (`b` - 1).

Write a recursive function `fast_multiply(a, b)` that returns the product of
`a` and `b` by these rules. Use the given functions `double` and `halve`.

`a` is an integer, and `b` is a non-negative integer that may have thirty
digits. Adding `a` to itself `b` times is then far too slow: the number of
steps must grow as the logarithm of `b`.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use the `*` operator.
- Do not use the `**` operator.
- Do not use `pow`.
- Your solution must use `double`.
- Your solution must use `halve`.
"""


def double(x):
    """Return twice x."""
    return x + x


def halve(x):
    """Return half of the even integer x."""
    return x // 2


def fast_multiply(a, b):
    """Return a times b, for a non-negative integer b.

    >>> fast_multiply(3, 4)
    12
    >>> fast_multiply(7, 6)
    42
    >>> fast_multiply(5, 0)
    0
    """
    "*** YOUR CODE HERE ***"
