# Week 8 Practice - Problem 13 - Intermediate (about 18 minutes)
# Check the examples:  python3 -m doctest p13_level_by_level.py

"""
# Level by Level

The *depth* of a node of a tree is the number of steps from the root down
to it: the root has the depth 0, the roots of its branches have the depth
1, and so on. This tree, with every branch below its tree and two spaces
further to the right, has nodes of the depths 0, 1, and 2:

```text
3
  1
    4
  2
    5
    9
  6
```

Write two functions.

- `labels_at(t, depth)` returns the list of the labels of the nodes of the
  tree `t` that have the given depth, from left to right. `depth` is a
  non-negative integer; if no node is that deep, the result is the empty
  list. For the tree above, the depth 2 gives `[4, 5, 9]`.
- `levels(t)` returns the list of these lists for the depths 0, 1, 2, and
  so on, down to the lowest node of the tree. For the tree above, that is
  `[[3], [1, 2, 6], [4, 5, 9]]`.

Plan before you write: `levels` is short when it uses `labels_at` and a
function of the lecture.

The trees of the hidden tests have at most 300 nodes, and no node is deeper
than 100.

## Restrictions

- Your solution must be recursive.
"""


from sicp import tree, label, branches, is_leaf


def labels_at(t, depth):
    """Return the list of the labels of the nodes of t that have the given depth.

    >>> t = tree(3, [tree(1, [tree(4)]), tree(2, [tree(5), tree(9)]), tree(6)])
    >>> labels_at(t, 0)
    [3]
    >>> labels_at(t, 2)
    [4, 5, 9]
    >>> labels_at(t, 3)
    []
    """
    "*** YOUR CODE HERE ***"


def levels(t):
    """Return the list of the lists of labels of t at the depths 0, 1, 2, ...

    >>> t = tree(3, [tree(1, [tree(4)]), tree(2, [tree(5), tree(9)]), tree(6)])
    >>> levels(t)
    [[3], [1, 2, 6], [4, 5, 9]]
    >>> levels(tree(7))
    [[7]]
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
