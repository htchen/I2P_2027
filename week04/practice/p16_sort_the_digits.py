# Week 4 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_sort_the_digits.py

"""
# Sort the Digits

The largest number that can be written with the digits of 2027 is 7220: the
same digits, in order from the largest to the smallest. Define two recursive
functions.

- `insert_digit(n, d)` takes a positive integer `n` whose decimal digits are
  already in order from the largest to the smallest, and a digit `d` from 0
  to 9. It returns the number that has the digits of `n` and the digit `d`,
  again in order from the largest to the smallest. For example,
  `insert_digit(820, 5)` is 8520.
- `sort_digits(n)` returns the number that has the decimal digits of `n` in
  order from the largest to the smallest. `n` is a non-negative integer. The
  function must use `insert_digit`.

A plan for `sort_digits`: sort the number without its last digit, and then
insert the last digit into the result.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.
- Do not use `sorted`.
- Your solution must use `insert_digit`.
"""


def insert_digit(n, d):
    """Return the digits of n and the digit d, from the largest to the smallest.

    >>> insert_digit(820, 5)
    8520
    >>> insert_digit(820, 9)
    9820
    >>> insert_digit(820, 0)
    8200
    """
    "*** YOUR CODE HERE ***"


def sort_digits(n):
    """Return the digits of n in order from the largest to the smallest.

    >>> sort_digits(2027)
    7220
    >>> sort_digits(314)
    431
    >>> sort_digits(5)
    5
    """
    "*** YOUR CODE HERE ***"
