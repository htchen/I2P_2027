# Week 1 Practice - Problem 13 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p13_reverse_three_digits.py

"""
# Reverse Three Digits

Write a function `reverse3(n)` that returns the number formed by the digits
of `n` in reverse order.

`n` is an integer with 100 <= n <= 999. The result is an ordinary number, so
zeros that would come first disappear: reversing 120 gives 21.

## Restrictions

- Do not use `str`.
"""


def reverse3(n):
    """Return the three-digit number n with its digits in reverse order.

    >>> reverse3(123)
    321
    >>> reverse3(120)
    21
    >>> reverse3(505)
    505
    """
    "*** YOUR CODE HERE ***"
