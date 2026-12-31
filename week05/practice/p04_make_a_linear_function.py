# Week 5 Practice - Problem 4 - Fundamental (about 5 minutes)
# Check the examples:  python3 -m doctest p04_make_a_linear_function.py

"""
# Make a Linear Function

Write a function `make_linear(a, b)` that returns a function. The function
that it returns takes a number `x` and returns `a * x + b`.

`a` and `b` are numbers. `make_linear` itself computes nothing: it only
makes the function. Different calls of `make_linear` make different
functions, and each one keeps its own `a` and `b`.
"""


def make_linear(a, b):
    """Return the function that maps x to a * x + b.

    >>> double_plus_three = make_linear(2, 3)
    >>> double_plus_three(5)
    13
    >>> double_plus_three(0)
    3
    >>> make_linear(1, -1)(10)
    9
    """
    "*** YOUR CODE HERE ***"
