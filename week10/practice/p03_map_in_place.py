# Week 10 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_map_in_place.py

"""
# Map in Place

The list comprehension `[f(x) for x in s]` makes a new list and leaves the
list `s` as it is. Write `map_in_place(f, s)`, which changes the list `s`
itself: every item `x` is replaced by `f(x)`.

The function calls `f` once for each item, from the first item to the
last, and it returns `None`.
"""


def map_in_place(f, s):
    """Replace every item x of the list s by f(x).

    >>> numbers = [1, 2, 3]
    >>> map_in_place(lambda x: x * x, numbers)
    >>> numbers
    [1, 4, 9]
    >>> words = ["to", "be", "or"]
    >>> print(map_in_place(len, words))
    None
    >>> words
    [2, 2, 2]
    """
    "*** YOUR CODE HERE ***"
