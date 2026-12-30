# Week 3 Practice - Problem 11 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p11_palindromic_number.py

"""
# Palindromic Number

A palindromic number reads the same from left to right and from right to
left: 7, 44, 505, and 12321 are palindromic. 120 is not, because a number
does not start with 0. Define three functions.

- `reverse_number(n)` returns the number whose decimal digits are the digits
  of `n` in reverse order. Zeros that would come first disappear: the reverse
  of 120 is 21.
- `is_palindrome(n)` returns whether `n` is palindromic. It must use
  `reverse_number`.
- `next_palindrome(n)` returns the smallest palindromic number that is
  greater than `n`. It must use `is_palindrome`.

`n` is a non-negative integer. For `next_palindrome` it has at most nine
digits.

## Restrictions

- Do not use `str`.
- Your solution must use `reverse_number`.
- Your solution must use `is_palindrome`.
- Do not use recursion; no function may call itself.
"""


def reverse_number(n):
    """Return the number formed by the digits of n in reverse order.

    >>> reverse_number(2027)
    7202
    >>> reverse_number(120)
    21
    """
    "*** YOUR CODE HERE ***"


def is_palindrome(n):
    """Return whether n reads the same in both directions.

    >>> is_palindrome(12321)
    True
    >>> is_palindrome(120)
    False
    """
    "*** YOUR CODE HERE ***"


def next_palindrome(n):
    """Return the smallest palindromic number that is greater than n.

    >>> next_palindrome(120)
    121
    >>> next_palindrome(99)
    101
    """
    "*** YOUR CODE HERE ***"
