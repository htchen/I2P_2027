# Week 12 Practice - Problem 14 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p14_a_search_tree_in_order.py

"""
# A Search Tree in Order

A *binary search tree* keeps numbers in nodes. Every node has a label and
at most two subtrees, `left` and `right`. All the labels in the left
subtree of a node are smaller than the label of the node, and all the
labels in its right subtree are larger. The classes `Node` and
`SearchTree` below build such a tree: `tree.add(x)` puts the number `x` at
its place, and `tree.root` is the top node, or `None` for an empty tree.

Write two methods of `SearchTree`. Both are generators.

- `__iter__` yields the numbers of the tree in increasing order. With this
  method a tree is an iterable, so `for x in tree`, `list(tree)`,
  `x in tree`, and `min(tree)` all work, and two loops can walk through
  one tree at the same time.
- `tree.between(low, high)` yields, in increasing order, the numbers `x`
  of the tree with `low <= x <= high`.

Both work one number at a time, and neither walks through parts of the
tree that it does not need. The tests count how often the attributes
`left` and `right` of the nodes are read, and they allow several times
what a careful walk needs. For example, a tree of 1023 numbers that is as
low as it can be has 10 levels, and a walk through all of it reads those
attributes 2046 times. In that tree `__iter__` may read them 100 times
before it has yielded its first five numbers, and `between` may read them
200 times for a range that holds six numbers.

Do not change `Node`, `__init__`, and `add`. Plan before you write: a
generator can call itself, and `yield from` hands on what the call yields.

## Restrictions

- Do not import anything.
"""


class Node:
    """A node of a search tree: a label, and two subtrees that are nodes or None."""

    def __init__(self, label):
        self.label = label
        self.left = None
        self.right = None


# Define your helper functions here.


class SearchTree:
    """A set of numbers, kept in a binary search tree.

    >>> tree = SearchTree()
    >>> for x in [50, 30, 70, 20, 40, 60, 80]:
    ...     tree.add(x)
    >>> list(tree)
    [20, 30, 40, 50, 60, 70, 80]
    >>> 40 in tree, 45 in tree, min(tree)
    (True, False, 20)
    >>> list(tree.between(35, 70))
    [40, 50, 60, 70]
    >>> [(a, b) for a in tree for b in tree if a + b == 50]
    [(20, 30), (30, 20)]
    """

    def __init__(self):
        self.root = None

    def add(self, x):
        """Add the number x to the tree, unless the tree has it already."""
        if self.root is None:
            self.root = Node(x)
            return
        node = self.root
        while x != node.label:
            if x < node.label:
                if node.left is None:
                    node.left = Node(x)
                node = node.left
            else:
                if node.right is None:
                    node.right = Node(x)
                node = node.right

    def __iter__(self):
        """Yield the numbers of the tree in increasing order."""
        "*** YOUR CODE HERE ***"

    def between(self, low, high):
        """Yield the numbers x with low <= x <= high, in increasing order."""
        "*** YOUR CODE HERE ***"
