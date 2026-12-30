# Week 3 Practice - Problem 6 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p06_sum_of_digits.py

"""
# Sum of Digits

The digit sum of a non-negative integer is the sum of its decimal digits.
Define two functions.

- `sum_digits(n)` returns the digit sum of `n`.
- `digital_root(n)` replaces `n` by its digit sum, again and again, until a
  single digit is left, and returns that digit. It must use `sum_digits`.

For example, the digit sum of 9875 is 29, the digit sum of 29 is 11, and the
digit sum of 11 is 2. So `digital_root(9875)` is 2.

`n` is a non-negative integer of any size.

## Restrictions

- Do not use `str`.
- Your solution must use `sum_digits`.
- Do not use recursion; no function may call itself.
"""


def sum_digits(n):
    """Return the sum of the decimal digits of the non-negative integer n.

    >>> sum_digits(2027)
    11
    >>> sum_digits(0)
    0
    """
    "*** YOUR CODE HERE ***"


def digital_root(n):
    """Return the single digit reached by taking digit sums repeatedly.

    >>> digital_root(9875)
    2
    >>> digital_root(7)
    7
    """
    "*** YOUR CODE HERE ***"
