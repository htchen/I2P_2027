# Week 5 Practice - Problem 1 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p01_sum_over_the_digits.py

"""
# A Sum over the Digits

Write a function `sum_digits_with(n, f)` that applies the function `f` to
every decimal digit of the non-negative integer `n` and returns the sum of
the results.

`f` takes one digit, an integer from 0 to 9, and returns a number. For
example, if `f` squares its argument, the result for 2027 is 4 + 0 + 4 + 49.
The number 0 has one digit, the digit 0.

One function then answers many questions about digits: their sum, how many
there are, how many of them are even. Only the argument `f` changes.

## Restrictions

- Do not use `str`.
"""


def sum_digits_with(n, f):
    """Return the sum of f(d) for every decimal digit d of n.

    >>> sum_digits_with(2027, lambda d: d * d)
    57
    >>> sum_digits_with(2027, lambda d: d)
    11
    >>> sum_digits_with(505, lambda d: 1 if d == 0 else 0)
    1
    """
    "*** YOUR CODE HERE ***"
