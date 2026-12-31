# Week 7 Practice - Problem 8 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p08_interleave_two_lists.py

"""
# Interleave Two Lists

`interleave(s, t)` returns the list that takes its items in turn from the
lists `s` and `t`: the first item of `s`, the first item of `t`, the second
item of `s`, the second item of `t`, and so on.

The two lists may have different lengths. When one of them has no more
items, the remaining items of the other one follow, in their order.

The function returns a new list and changes neither `s` nor `t`. The lists
of the hidden tests have at most 150 items each.
"""


def interleave(s, t):
    """Return the list that takes its items in turn from the lists s and t.

    >>> interleave([1, 2, 3], ["a", "b", "c"])
    [1, 'a', 2, 'b', 3, 'c']
    >>> interleave([1, 2, 3, 4, 5], [10, 20])
    [1, 10, 2, 20, 3, 4, 5]
    >>> interleave([], [10, 20])
    [10, 20]
    """
    "*** YOUR CODE HERE ***"
