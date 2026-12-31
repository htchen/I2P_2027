# Week 8 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_reading_a_tree.py

"""
# Reading a Tree

Write three functions that read a tree. A tree has a label and a list of
branches, and every branch is a tree. Take the trees apart with `label`,
`branches`, and `is_leaf` from the module `sicp`.

- `largest_label(t)` returns the largest label of the tree `t`, whose
  labels are numbers.
- `count_label(t, x)` returns the number of nodes of the tree `t` whose
  label is equal to `x`.
- `all_labels(t)` returns the list of all labels of the tree `t`: first
  the label of `t` itself, then all labels of its first branch, then all
  labels of its second branch, and so on.

The trees of the hidden tests have at most 300 nodes, and no leaf is more
than 150 steps below the root.

## Restrictions

- Your solution must be recursive.
"""


from sicp import tree, label, branches, is_leaf


def largest_label(t):
    """Return the largest label of the tree of numbers t.

    >>> largest_label(tree(3, [tree(1), tree(7, [tree(5)])]))
    7
    >>> largest_label(tree(-2))
    -2
    """
    "*** YOUR CODE HERE ***"


def count_label(t, x):
    """Return the number of nodes of the tree t whose label is equal to x.

    >>> count_label(tree(1, [tree(2), tree(1, [tree(1)])]), 1)
    3
    >>> count_label(tree(1, [tree(2)]), 5)
    0
    """
    "*** YOUR CODE HERE ***"


def all_labels(t):
    """Return the list of all labels of the tree t, the label of t first.

    >>> all_labels(tree(3, [tree(1), tree(7, [tree(5)])]))
    [3, 1, 7, 5]
    >>> all_labels(tree("a"))
    ['a']
    """
    "*** YOUR CODE HERE ***"
