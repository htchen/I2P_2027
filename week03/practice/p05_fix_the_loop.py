# Week 3 Practice - Problem 5 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_loop.py

"""
# Fix the Loop

The function `count_multiples(n, d)` is meant to return how many of the
integers 1, 2, ..., `n` are multiples of `d`. Both arguments are positive
integers.

The first example in its docstring passes, but the second one fails. Find the
bug in the loop and repair it. Trace the failing call with a state table
before you change anything.

## Restrictions

- Use a `while` loop.
- Do not use recursion; no function may call itself.
"""


def count_multiples(n, d):
    """Return how many of the integers 1, 2, ..., n are multiples of d.

    >>> count_multiples(10, 3)
    3
    >>> count_multiples(12, 3)
    4
    """
    count = 0
    k = 1
    while k < n:
        if k % d == 0:
            count = count + 1
        k = k + 1
    return count
