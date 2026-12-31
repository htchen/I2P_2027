# Week 16 Practice - Problem 5 - Fundamental (about 10 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_flattening.py

"""
# Fix the Flattening

The items of a *nested list* are atoms and nested lists. An atom is any
value that is not a list: a number, a string, a tuple.

`flatten(x)` should return the list of the atoms of the nested list `x`,
from left to right, whatever their depth. For
`[1, [2, [3, 4]], 5]` that is `[1, 2, 3, 4, 5]`. The result is a new
list, and `x` is not changed.

The function below is written in the style of Week 8: look at the first
item, and call the function for the rest. It stops with an error for
every list, and that is not its only mistake. Find the mistakes and
repair them.

The lists of the tests have at most 300 items each, and they are nested
at most 100 deep.
"""


def flatten(x):
    """Return the list of the atoms of the nested list x, from left to right.

    >>> flatten([1, [2, [3, 4]], 5])
    [1, 2, 3, 4, 5]
    >>> flatten([[1, 2], [3, 4]])
    [1, 2, 3, 4]
    >>> flatten([])
    []
    >>> flatten(["ab", ["cd"]])
    ['ab', 'cd']
    """
    if not isinstance(x[0], list):
        return [x[0]] + flatten(x[1:])
    return [flatten(x[0])] + flatten(x[1:])
