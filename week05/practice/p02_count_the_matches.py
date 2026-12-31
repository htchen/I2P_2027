# Week 5 Practice - Problem 2 - Fundamental (about 6 minutes)
# Check the examples:  python3 -m doctest p02_count_the_matches.py

"""
# Count the Matches

Write a function `count_matches(test, a, b)` that returns how many of the
integers `a`, `a` + 1, ..., `b` pass a test.

`test` is a function that takes one integer and returns `True` or `False`.
`a` and `b` are integers. If `a` is greater than `b`, there is nothing to
count, and the result is 0.

The range may contain 100000 integers, so use a loop.
"""


def count_matches(test, a, b):
    """Return how many of the integers a, a + 1, ..., b pass the test.

    >>> count_matches(lambda k: k % 2 == 0, 1, 10)
    5
    >>> count_matches(lambda k: k * k < 50, 1, 100)
    7
    >>> count_matches(lambda k: k > 0, 5, 4)
    0
    """
    "*** YOUR CODE HERE ***"
