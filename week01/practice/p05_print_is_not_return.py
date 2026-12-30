# Week 1 Practice - Problem 5 - Fundamental (about 5 minutes)
# Check the examples:  python3 -m doctest p05_print_is_not_return.py

"""
# Print Is Not Return

The function `double` was meant to return twice its argument, and `quadruple`
calls `double` twice. The example for `double` already passes, yet
`quadruple(3)` stops with an error instead of returning 12.

Find the bug and repair it. Leave `quadruple` as it is.

## Restrictions

- Your solution must use `double`.
"""


def double(x):
    """Return twice x.

    >>> double(4)
    8
    """
    print(x * 2)


def quadruple(x):
    """Return four times x.

    >>> quadruple(3)
    12
    """
    return double(double(x))
