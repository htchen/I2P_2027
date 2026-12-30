# Week 1 Practice - Problem 9 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p09_swap_two_digits.py

"""
# Swap Two Digits

Write a function `swap_digits(n)` that exchanges the tens digit and the ones
digit of `n` and returns the resulting number.

`n` is an integer with 0 <= n <= 99. A number below 10 has the tens digit 0,
so swapping 4 gives 40, and swapping 50 gives 5.

## Restrictions

- Do not use `str`.
"""


def swap_digits(n):
    """Return n with its tens digit and ones digit exchanged.

    >>> swap_digits(37)
    73
    >>> swap_digits(50)
    5
    >>> swap_digits(4)
    40
    """
    "*** YOUR CODE HERE ***"
