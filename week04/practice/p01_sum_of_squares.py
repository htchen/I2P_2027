# Week 4 Practice - Problem 1 - Fundamental (about 5 minutes)
# Check the examples:  python3 -m doctest p01_sum_of_squares.py

"""
# Sum of Squares

Write a recursive function `sum_squares(n)` that returns the sum of the
squares of the integers from 1 to `n`: 1 * 1 + 2 * 2 + ... + `n` * `n`.

`n` is a non-negative integer. The sum of no numbers, `sum_squares(0)`, is 0.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
"""


def sum_squares(n):
    """Return 1 * 1 + 2 * 2 + ... + n * n.

    >>> sum_squares(3)
    14
    >>> sum_squares(1)
    1
    >>> sum_squares(0)
    0
    """
    "*** YOUR CODE HERE ***"
