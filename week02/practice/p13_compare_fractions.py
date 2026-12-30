# Week 2 Practice - Problem 13 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p13_compare_fractions.py

"""
# Compare Fractions

Write a function `compare_fractions(a, b, c, d)` that compares the fraction
a/b with the fraction c/d. It returns

- `-1` if a/b is smaller than c/d,
- `0` if the two fractions are equal,
- `1` if a/b is larger than c/d.

All four arguments are integers, and the denominators `b` and `d` are
positive. The result must be exact even when the arguments have thirty
digits, so compare with integer arithmetic only.

## Restrictions

- Do not use the `/` operator.
"""


def compare_fractions(a, b, c, d):
    """Return -1, 0, or 1 as a/b is smaller than, equal to, or larger than c/d.

    >>> compare_fractions(1, 2, 3, 4)
    -1
    >>> compare_fractions(2, 4, 1, 2)
    0
    >>> compare_fractions(3, 4, 2, 3)
    1
    """
    "*** YOUR CODE HERE ***"
