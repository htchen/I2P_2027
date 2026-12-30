# Week 1 Practice - Problem 11 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p11_two_larger_squares.py

"""
# Sum of the Two Larger Squares

Write a function `two_larger_squares(a, b, c)` that takes three numbers and
returns the sum of the squares of the two larger ones.

For example, the two larger numbers among 1, 2, and 3 are 2 and 3, so the
result is 4 + 9 = 13. "Larger" refers to the numbers themselves, not to their
squares: among -5, 1, and 2 the two larger numbers are 1 and 2. If two of the
numbers are equal, either of them may be counted.

Hint: you know the built-in functions `max` and `min`.

## Restrictions

- Do not use `if` statements or conditional expressions.
- Do not use `sorted`.
"""


def two_larger_squares(a, b, c):
    """Return the sum of the squares of the two larger numbers among a, b, c.

    >>> two_larger_squares(1, 2, 3)
    13
    >>> two_larger_squares(5, 3, 4)
    41
    >>> two_larger_squares(-5, 1, 2)
    5
    """
    "*** YOUR CODE HERE ***"
