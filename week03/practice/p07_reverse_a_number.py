# Week 3 Practice - Problem 7 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p07_reverse_a_number.py

"""
# Reverse a Number

Write a function `reverse_number(n)` that returns the number whose decimal
digits are the digits of `n` in reverse order.

`n` is a non-negative integer with any number of digits. The result is an
ordinary number, so zeros that would come first disappear: reversing 1200
gives 21.

## Restrictions

- Do not use `str`.
- Do not use recursion; no function may call itself.
"""


def reverse_number(n):
    """Return the number formed by the digits of n in reverse order.

    >>> reverse_number(2027)
    7202
    >>> reverse_number(1200)
    21
    >>> reverse_number(7)
    7
    """
    "*** YOUR CODE HERE ***"
