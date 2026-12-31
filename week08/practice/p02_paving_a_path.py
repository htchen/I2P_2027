# Week 8 Practice - Problem 2 - Fundamental (about 7 minutes)
# Check the examples:  python3 -m doctest p02_paving_a_path.py

"""
# Paving a Path

A garden path is 1 stone wide and `n` units long. It is paved from one end
to the other with stones of three kinds:

- a red stone, which is 1 unit long,
- a grey stone, which is 1 unit long,
- a long stone, which is 2 units long.

There are as many stones of each kind as the path needs. Two pavings are
different if, somewhere along the path, they have stones of different
kinds. A path of length 2 can be paved in 5 ways: red red, red grey,
grey red, grey grey, and long.

Write `count_pavings(n)`, which returns the number of ways to pave a path
of length `n`. `n` is a non-negative integer. A path of length 0 is paved
in one way: with no stones at all.

Design the recursion by the first stone of the path: say what the cases
are, and what is left to pave in each of them. The hidden tests use paths
up to length 12.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
"""


def count_pavings(n):
    """Return the number of ways to pave a path of length n.

    >>> count_pavings(1)
    2
    >>> count_pavings(2)
    5
    >>> count_pavings(3)
    12
    """
    "*** YOUR CODE HERE ***"
