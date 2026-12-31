# Week 4 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_sum_of_the_even_digits.py

"""
# Sum of the Even Digits

Write a recursive function `sum_even_digits(n)` that returns the sum of the
even decimal digits of `n`. Odd digits are not added. A number without an
even digit gives 0.

`n` is a non-negative integer.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.
"""


def sum_even_digits(n):
    """Return the sum of the even decimal digits of n.

    >>> sum_even_digits(2468)
    20
    >>> sum_even_digits(2027)
    4
    >>> sum_even_digits(135)
    0
    """
    "*** YOUR CODE HERE ***"
