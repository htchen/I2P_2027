# Week 4 Practice - Problem 9 - Standard (about 10 minutes)
# Check the examples:  python3 -m doctest p09_ackermann.py

"""
# Ackermann's Function

Ackermann's function takes two non-negative integers `m` and `n`. It is
defined by three rules:

- A(0, `n`) = `n` + 1
- A(`m`, 0) = A(`m` - 1, 1), for `m` > 0
- A(`m`, `n`) = A(`m` - 1, A(`m`, `n` - 1)), for `m` > 0 and `n` > 0

Write a recursive function `ackermann(m, n)` that returns A(`m`, `n`).

In the third rule, one recursive call is the argument of another. The
values grow extremely fast as `m` grows: A(4, 2) has 19729 digits. The tests
use `m` from 0 to 3 only, with values of at most 253.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
"""


def ackermann(m, n):
    """Return the value of Ackermann's function for m and n.

    >>> ackermann(0, 5)
    6
    >>> ackermann(1, 2)
    4
    >>> ackermann(2, 3)
    9
    >>> ackermann(3, 3)
    61
    """
    "*** YOUR CODE HERE ***"
