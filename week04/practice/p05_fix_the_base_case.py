# Week 4 Practice - Problem 5 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_base_case.py

"""
# Fix the Base Case

The function `count_sevens(n)` is meant to return how many of the decimal
digits of `n` are 7. `n` is a non-negative integer.

The first example in its docstring passes, but the second one fails. Find
the bug and repair it. Make the three checks of the leap of faith before you
change anything. Is the base case right? Is the result right if the
recursive call is right? Does every call come closer to the base case?

## Restrictions

- Your solution must be recursive.
- Do not use loops or comprehensions.
- Do not use `str`.
"""


def count_sevens(n):
    """Return how many decimal digits of n are 7.

    >>> count_sevens(2027)
    1
    >>> count_sevens(717)
    2
    """
    if n < 10:
        return 0
    if n % 10 == 7:
        return 1 + count_sevens(n // 10)
    return count_sevens(n // 10)
