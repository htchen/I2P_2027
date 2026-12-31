# Week 12 Practice - Problem 15 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p15_the_same_fringe.py

"""
# The Same Fringe

In this problem a *tree* is either a leaf, which is an integer, or an
iterable of trees: a list, a tuple, or an iterator such as a generator.
The *fringe* of a tree is the series of its leaves, read from left to
right. The trees `[1, [2, 3]]` and `[[1], [], [2], 3]` have different
shapes and the same fringe: 1, 2, 3. A tree that is a leaf has a fringe of
one leaf.

Write `same_fringe(a, b)`, which returns `True` if the two trees have the
same fringe, and `False` otherwise. Two fringes are the same if they have
the same number of leaves and the leaves at each position are equal.

A tree may be very large, and a tree that is an iterator may have no end.
So do not build the two fringes and compare them afterwards. Compare one
leaf of each tree at a time, and stop at the first position where the
fringes differ: the function asks neither tree for leaves after that
position. An iterator inside a tree can be read only once.

Plan before you write: which helper function turns a tree into something
that gives its leaves one at a time, and how do you notice that one fringe
ends before the other?

## Restrictions

- Do not import anything.
"""


# Define your helper functions here.


def same_fringe(a, b):
    """Return True if the trees a and b have the same leaves in the same order.

    >>> same_fringe([1, [2, 3]], [[1], [], [2], 3])
    True
    >>> same_fringe([1, [2, 3]], [1, [3, 2]])
    False
    >>> same_fringe([1, 2], [1, 2, 3])
    False
    >>> same_fringe((k for k in range(10 ** 9)), [0, 1, [2, 30], 4])
    False
    """
    "*** YOUR CODE HERE ***"
