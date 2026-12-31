# Week 10 Practice - Problem 1 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p01_an_accumulator.py

"""
# An Accumulator

An accumulator is a function that keeps a running total. Each time it is
called with a number, it adds the number to its total and returns the new
total.

Write `make_accumulator(total)`. It returns an accumulator whose total
starts at the number `total`. Every accumulator has a total of its own:
adding to one of them does not change another.
"""


def make_accumulator(total):
    """Return a function that adds its argument to a running total and
    returns the new total. The total starts at the number total.

    >>> acc = make_accumulator(100)
    >>> acc(10)
    110
    >>> acc(10)
    120
    >>> other = make_accumulator(0)
    >>> other(5)
    5
    >>> acc(1)
    121
    """
    "*** YOUR CODE HERE ***"
