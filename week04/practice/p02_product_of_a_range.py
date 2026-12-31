# Week 4 Practice - Problem 2 - Fundamental (about 6 minutes)
# Check the examples:  python3 -m doctest p02_product_of_a_range.py

"""
# Product of a Range

Write a recursive function `range_product(a, b)` that returns the product of
the integers from `a` to `b`, both included: `a` * (`a` + 1) * ... * `b`.

`a` and `b` are integers. If `a` is larger than `b`, there is no integer in
the range, and the product of no numbers is 1. The range holds at most 300
integers.

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not import anything.
"""


def range_product(a, b):
    """Return the product a * (a + 1) * ... * b; an empty range gives 1.

    >>> range_product(3, 5)
    60
    >>> range_product(4, 4)
    4
    >>> range_product(5, 3)
    1
    """
    "*** YOUR CODE HERE ***"
