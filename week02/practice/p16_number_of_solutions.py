# Week 2 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_number_of_solutions.py

"""
# Number of Solutions

Write a function `count_solutions(a, b, c)` that returns how many different
real numbers x satisfy the equation

    a * x * x + b * x + c = 0

The coefficients `a`, `b`, and `c` are integers. Each of them may be
positive, negative, or zero. If every real number satisfies the equation,
return `-1`.

The result must be exact for coefficients of any size, so use integer
arithmetic only.
"""


def count_solutions(a, b, c):
    """Return the number of real solutions of a*x*x + b*x + c = 0; -1 if all x.

    >>> count_solutions(1, -3, 2)
    2
    >>> count_solutions(1, 2, 1)
    1
    >>> count_solutions(1, 0, 1)
    0
    """
    "*** YOUR CODE HERE ***"
