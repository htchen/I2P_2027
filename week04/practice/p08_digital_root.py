# Week 4 Practice - Problem 8 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p08_digital_root.py

"""
# Digital Root

Add the decimal digits of a number. If the result has more than one digit,
add the digits of the result, and go on until one digit is left. This digit
is the digital root of the number. For 9875 the sums are 29, then 11, then
2, so the digital root of 9875 is 2.

Last week these two functions were written with loops (Week 3, Problem 6).
Write them again as recursive functions, without a loop.

- `sum_digits(n)` returns the sum of the decimal digits of `n`.
- `digital_root(n)` returns the digital root of `n`. It must use
  `sum_digits`.

`n` is a non-negative integer.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.
- Your solution must use `sum_digits`.
"""


def sum_digits(n):
    """Return the sum of the decimal digits of n.

    >>> sum_digits(9875)
    29
    >>> sum_digits(7)
    7
    """
    "*** YOUR CODE HERE ***"


def digital_root(n):
    """Return the digital root of n.

    >>> digital_root(9875)
    2
    >>> digital_root(38)
    2
    >>> digital_root(7)
    7
    """
    "*** YOUR CODE HERE ***"
