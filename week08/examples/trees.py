"""Week 8 example: trees with labels.

A tree has a label and a list of branches, and each branch is a tree. A
leaf is a tree without branches. The functions tree, label, branches, and
is_leaf of the module sicp are the constructor and the selectors.

A function on a tree combines the label with the answers for the branches,
[f(b) for b in branches(t)]. Often the empty list of a leaf ends the
recursion without a case of its own.

Run this file:    python3 trees.py
The file sicp.py must be in the same folder.

Draw the tree t on paper first. Then check your drawing against the output
of print_tree.
"""

from sicp import tree, label, branches, is_leaf


def count_leaves(t):
    """Return the number of leaves of the tree t.

    >>> count_leaves(tree(3, [tree(1), tree(2, [tree(1), tree(1)])]))
    3
    >>> count_leaves(tree(7))
    1
    """
    if is_leaf(t):
        return 1
    return sum([count_leaves(b) for b in branches(t)])


def count_nodes(t):
    """Return the number of nodes of the tree t.

    >>> count_nodes(tree(3, [tree(1), tree(2, [tree(1), tree(1)])]))
    5
    """
    return 1 + sum([count_nodes(b) for b in branches(t)])


def height(t):
    """Return the height of the tree t: the number of steps from the root
    down to the lowest leaf.

    >>> height(tree(3, [tree(1), tree(2, [tree(1), tree(1)])]))
    2
    >>> height(tree(7))
    0
    """
    if is_leaf(t):
        return 0
    return 1 + max([height(b) for b in branches(t)])


def leaves(t):
    """Return the list of the labels of the leaves of t, from left to right.

    >>> leaves(tree(3, [tree(1), tree(2, [tree(5), tree(8)])]))
    [1, 5, 8]
    """
    if is_leaf(t):
        return [label(t)]
    return [x for b in branches(t) for x in leaves(b)]


def tree_map(f, t):
    """Return a tree like t in which f has been applied to every label.

    >>> tree_map(lambda x: x * x, tree(3, [tree(1), tree(2)]))
    tree(9, [tree(1), tree(4)])
    """
    return tree(f(label(t)), [tree_map(f, b) for b in branches(t)])


def print_tree(t, indent=0):
    """Print the labels of t, one on a line, each branch below its tree
    and two spaces further to the right.

    >>> print_tree(tree(3, [tree(1), tree(2, [tree(5)])]))
    3
      1
      2
        5
    """
    print("  " * indent + str(label(t)))
    for b in branches(t):
        print_tree(b, indent + 1)


def paths(t):
    """Return the list of all paths from the root of t to a leaf.

    A path is the list of the labels on the way.

    >>> paths(tree(3, [tree(1), tree(2, [tree(5), tree(1)])]))
    [[3, 1], [3, 2, 5], [3, 2, 1]]
    """
    if is_leaf(t):
        return [[label(t)]]
    return [[label(t)] + p for b in branches(t) for p in paths(b)]


def mirror(t):
    """Return a tree like t with the branches of every node in reverse order.

    A variation of tree_map: the labels stay, and the shape changes.

    >>> mirror(tree(1, [tree(2, [tree(4), tree(5)]), tree(3)]))
    tree(1, [tree(3), tree(2, [tree(5), tree(4)])])
    """
    return tree(label(t), [mirror(b) for b in branches(t)][::-1])


def fib_tree(n):
    """Return the tree of the calls of fib(n). The label of a node is the
    value that its call returns.

    >>> fib_tree(3)
    tree(2, [tree(1, [tree(1), tree(0)]), tree(1)])
    """
    if n < 2:
        return tree(n)
    left = fib_tree(n - 1)
    right = fib_tree(n - 2)
    return tree(label(left) + label(right), [left, right])


t = tree(3, [tree(1), tree(2, [tree(1), tree(1)])])

print("A tree of numbers")
print("  the tree:", t)
print("  its label:", label(t), "  the labels of its branches:",
      [label(b) for b in branches(t)])
print("  leaves:", count_leaves(t), "  nodes:", count_nodes(t), "  height:", height(t))
print("  squared:", tree_map(lambda x: x * x, t))
print("  mirrored:", mirror(t))

print()
print("A tree of names")
staff = tree("Ada", [tree("Ben", [tree("Dan"), tree("Eve")]),
                     tree("Cy", [tree("Fay")])])
print_tree(staff)
print("  the leaves:", leaves(staff))
for path in paths(staff):
    print("  a path:", " > ".join(path))

print()
print("The tree of calls of fib(5), as a value")
f5 = fib_tree(5)
print_tree(f5)
print("  nodes, which are calls:", count_nodes(f5))
print("  height:", height(f5), "  so at most", height(f5) + 1, "frames at one time")
print("  the leaves add up to the result:", leaves(f5), "->", sum(leaves(f5)))
