# Week 4 Practice - Problem 6 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p06_binary_numerals.py

"""
# Binary Numerals

The binary numeral of 5 is 101, because 5 = 1 * 4 + 0 * 2 + 1 * 1. In this
problem a binary numeral is written as an ordinary integer whose decimal
digits are all 0 or 1: the integer one hundred and one stands for the
numeral 101. Define two recursive functions.

- `to_binary(n)` returns the binary numeral of the non-negative integer `n`,
  written in this way.
- `from_binary(b)` goes the other way. `b` is a non-negative integer whose
  decimal digits are all 0 or 1. The function returns the number that has
  this binary numeral.

Two facts help. The last binary digit of `n` is `n % 2`, and the binary
digits before it are those of `n // 2`.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `bin`.
- Do not use `int`.
- Do not use `str`.
- Do not use `format`.
"""


def to_binary(n):
    """Return the binary numeral of n as an integer with the digits 0 and 1.

    >>> to_binary(5)
    101
    >>> to_binary(2)
    10
    >>> to_binary(0)
    0
    """
    "*** YOUR CODE HERE ***"


def from_binary(b):
    """Return the number whose binary numeral is b.

    >>> from_binary(101)
    5
    >>> from_binary(10)
    2
    >>> from_binary(0)
    0
    """
    "*** YOUR CODE HERE ***"
