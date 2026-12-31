# Week 9 Practice - Problem 13 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p13_sets_as_binary_trees.py

"""
# Sets as Binary Trees

A search in an ordered list can jump to the middle, because Python reaches
every position of a list in one step. Another representation of sets has
the middle built in: the binary search tree. Such a tree is either empty,
or it has an entry, which is one element of the set, a left branch, and a
right branch. The branches are trees again. All elements in the left branch
are smaller than the entry, and all elements in the right branch are
larger. Here is a tree for the set of 1, 3, 5, 7, 9, and 11. The left
branch of a tree stands below it first and the right branch second, each
two spaces further to the right; `-` is an empty branch, and the empty
branches of 1, 5, and 11 are left out.

```text
7
  3
    1
    5
  9
    -
    11
```

Is 5 in this set? It is smaller than the entry 7, so only the left branch
can hold it: one comparison has ruled out half of the tree.

The data type is given below: the empty tree `EMPTY`, the predicate
`is_empty(t)`, the constructor `make_tree(x, left, right)`, and the
selectors `entry(t)`, `left_branch(t)`, and `right_branch(t)`. Write three
functions above this barrier. The elements are numbers.

- `tree_has(x, t)` returns `True` if `x` is an element of the tree `t`, and
  `False` otherwise. It goes down one path of the tree only.
- `tree_adjoin(x, t)` returns a tree that holds `x` and the elements of
  `t`. If `x` is in `t` already, the result is a tree like `t`. Otherwise
  `x` becomes the entry of a new tree at the bottom, at the place where the
  search for it ended, and everything else keeps its place.
- `tree_elements(t)` returns the list of the elements of `t` in increasing
  order.

Some of the hidden tests replace the six given names by those of another
representation. Others count how often `tree_has` and `tree_adjoin` compare
`x` with an element: in a tree of 1023 elements in which no path is longer
than 10 entries, they allow 40 comparisons. No tree of the tests is more
than 100 entries deep.

## Restrictions

- Your solution must be recursive.
- Do not use indexing or slicing.
"""


EMPTY = ()


def is_empty(t):
    """Return True if the tree t is empty."""
    return t == ()


def make_tree(x, left, right):
    """Return the tree with the entry x and the two given trees as branches."""
    return (x, left, right)


def entry(t):
    """Return the entry of the tree t, which is not empty."""
    return t[0]


def left_branch(t):
    """Return the left branch of the tree t, which is not empty."""
    return t[1]


def right_branch(t):
    """Return the right branch of the tree t, which is not empty."""
    return t[2]


def tree_has(x, t):
    """Return True if x is an element of the binary search tree t.

    >>> small = make_tree(7, make_tree(3, EMPTY, EMPTY), make_tree(9, EMPTY, EMPTY))
    >>> tree_has(9, small)
    True
    >>> tree_has(5, small)
    False
    """
    "*** YOUR CODE HERE ***"


def tree_adjoin(x, t):
    """Return a binary search tree that holds x and the elements of t.

    >>> tree_adjoin(7, EMPTY)
    (7, (), ())
    >>> tree_adjoin(3, tree_adjoin(7, EMPTY))
    (7, (3, (), ()), ())
    >>> tree_adjoin(7, tree_adjoin(7, EMPTY))
    (7, (), ())
    """
    "*** YOUR CODE HERE ***"


def tree_elements(t):
    """Return the list of the elements of the binary search tree t, in
    increasing order.

    >>> small = make_tree(7, make_tree(3, EMPTY, EMPTY), make_tree(9, EMPTY, EMPTY))
    >>> tree_elements(small)
    [3, 7, 9]
    >>> tree_elements(EMPTY)
    []
    """
    "*** YOUR CODE HERE ***"
