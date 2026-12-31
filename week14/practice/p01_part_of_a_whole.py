# Week 14 Practice - Problem 1 - Fundamental (about 6 minutes)
# Check the examples:  python3 -m doctest p01_part_of_a_whole.py

"""
# Part of a Whole

Write `percentage(part, whole)`, which returns `100 * part / whole`: how
many percent of `whole` the number `part` is. The function refuses
arguments that make no sense. It checks three things, in this order, and
raises an exception at the first one that fails.

1. `part` and `whole` are numbers: each of them is an `int` or a `float`.
   If one of them is not, the function raises a `TypeError` with the
   message `"part and whole must be numbers"`.
2. `whole` is greater than 0. If it is not, the function raises a
   `ValueError` with the message `"whole must be positive"`.
3. `part` is at least 0 and at most `whole`. If it is not, the function
   raises a `ValueError` with the message
   `"part must be between 0 and whole"`.

The tests do not use `True` or `False` as an argument.
"""


def percentage(part, whole):
    """Return how many percent of whole the number part is.

    >>> percentage(1, 4)
    25.0
    >>> percentage(30, 30)
    100.0
    >>> percentage(5, 0)
    Traceback (most recent call last):
        ...
    ValueError: whole must be positive
    >>> percentage("1", 4)
    Traceback (most recent call last):
        ...
    TypeError: part and whole must be numbers
    """
    "*** YOUR CODE HERE ***"
