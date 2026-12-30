# Week 1 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_check_digit.py

"""
# Check Digit

A product code has six digits. To catch typing mistakes, a seventh digit, the
check digit, is computed from the six and printed after them.

Write the code with six digits, adding zeros on the left if it is shorter.
Let s be three times the sum of the first, third, and fifth digits, plus the
sum of the second, fourth, and sixth digits. The check digit is the smallest
non-negative integer that makes s plus the check digit a multiple of 10.

For the code 123456, s = 3 * (1 + 3 + 5) + (2 + 4 + 6) = 39, so the check
digit is 1.

Define two functions.

- `digit(n, k)` returns the digit of the non-negative integer `n` that stands
  `k` places from the right end. `digit(n, 0)` is the ones digit. A place
  beyond the left end of the number holds 0.
- `check_digit(code)` returns the check digit of `code`, an integer with
  0 <= code <= 999999. It must use `digit`.

## Restrictions

- Your solution must use `digit`.
- Do not use `str`.
"""


def digit(n, k):
    """Return the digit of n that stands k places from the right end.

    >>> digit(2027, 0)
    7
    >>> digit(2027, 3)
    2
    >>> digit(2027, 5)
    0
    """
    "*** YOUR CODE HERE ***"


def check_digit(code):
    """Return the check digit of a six-digit product code.

    >>> check_digit(123456)
    1
    >>> check_digit(17)
    0
    """
    "*** YOUR CODE HERE ***"
