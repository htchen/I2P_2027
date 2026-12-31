# Week 16 Practice - Problem 1 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p01_smallest_multiple.py

"""
# Smallest Multiple

2520 is the smallest positive integer that each of the numbers 1, 2, ..., 10
divides without a remainder.

Write `smallest_multiple(n)`. It returns the smallest positive integer
that every integer from 1 to `n` divides. `n` is a positive integer.

Trying 1, 2, 3, ... until a number fits is far too slow: the answer for
`n` = 40 has 16 digits. Build the answer step by step, as the loops of
Week 3 do. Suppose that `m` is the answer for the numbers from 1 to
`k` - 1. Then the answer for the numbers from 1 to `k` is the smallest
common multiple of `m` and `k`, and that is the product of the two
numbers divided by their greatest common divisor.

Write the function for the greatest common divisor yourself: it is
Euclid's algorithm of Week 3.

## Restrictions

- Do not import anything.
"""


def smallest_multiple(n):
    """Return the smallest positive integer that every integer from 1 to n divides.

    >>> smallest_multiple(10)
    2520
    >>> smallest_multiple(6)
    60
    >>> smallest_multiple(1)
    1
    >>> smallest_multiple(40)
    5342931457063200
    """
    "*** YOUR CODE HERE ***"
