# Week 8 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_every_tree_with_n_nodes.py

"""
# Every Tree with n Nodes

Write `all_trees(n)`, which returns the list of all trees with `n` nodes.
`n` is a positive integer.

Two trees are the same if they have the same shape, and the order of the
branches belongs to the shape: a tree whose first branch is a leaf and
whose second branch is not is another tree than its mirror image. The
label of every node is the number of nodes of the tree whose root it is,
so the label of a leaf is 1 and the label of the root of the whole tree is
`n`. With every branch below its tree, these are the two trees with 3
nodes:

```text
3          3
  2          1
    1        1
```

The list has every tree once, in any order. There are 5 trees with 4
nodes, 14 with 5 nodes, and 42 with 6 nodes.

Plan before you write. A tree with `n` nodes is a root and a list of trees
that have `n` - 1 nodes together. So write a second function, which
returns all lists of trees that have a given number of nodes together, and
let the two functions call each other. For the lists of trees, make one
case for every size that the first tree can have. Build the trees with
`tree` from the module `sicp`.

The hidden tests use `n` up to 8, for which there are 429 trees.
"""


from sicp import tree, label, branches, is_leaf


def all_trees(n):
    """Return the list of all trees with n nodes.

    >>> all_trees(1)
    [tree(1)]
    >>> all_trees(2)
    [tree(2, [tree(1)])]
    >>> sorted([str(t) for t in all_trees(3)])
    ['tree(3, [tree(1), tree(1)])', 'tree(3, [tree(2, [tree(1)])])']
    >>> len(all_trees(4))
    5
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
