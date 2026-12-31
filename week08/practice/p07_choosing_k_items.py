# Week 8 Practice - Problem 7 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p07_choosing_k_items.py

"""
# Choosing k Items

Write `choose(s, k)`, which returns the list of all ways to choose `k`
items of the list `s`. A way is the list of the chosen items, in the order
that they have in `s`.

`s` is a list, no two items of which are equal, and `k` is a non-negative
integer. The ways that contain the first item of `s` come first; among
them, and among the others, the ways are ordered by the same rule, applied
to the rest of `s`. There is one way to choose no items, and there is no
way to choose more items than `s` has.

Do not change the list `s`. The lists of the hidden tests have at most 14
items.

## Restrictions

- Your solution must be recursive.
- Do not import anything.
"""


def choose(s, k):
    """Return the list of all ways to choose k items of the list s.

    >>> choose([1, 2, 3, 4], 2)
    [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    >>> choose(["a", "b", "c"], 3)
    [['a', 'b', 'c']]
    >>> choose([1, 2, 3], 0)
    [[]]
    """
    "*** YOUR CODE HERE ***"
