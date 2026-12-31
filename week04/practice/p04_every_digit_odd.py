# Week 4 Practice - Problem 4 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p04_every_digit_odd.py

"""
# Every Digit Odd

Write a recursive function `all_digits_odd(n)` that returns whether every
decimal digit of `n` is odd. The result is `True` or `False`.

`n` is a non-negative integer. The number 0 has one digit, which is even.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.
"""


def all_digits_odd(n):
    """Return whether every decimal digit of n is odd.

    >>> all_digits_odd(1359)
    True
    >>> all_digits_odd(1259)
    False
    >>> all_digits_odd(7)
    True
    """
    "*** YOUR CODE HERE ***"
