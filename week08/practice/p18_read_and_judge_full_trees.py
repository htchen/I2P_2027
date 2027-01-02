# Week 8 Practice - Problem 18 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p18_read_and_judge_full_trees.py

"""
# Read and Judge: Full Trees

A tree is *full* if every one of its nodes has either no branches or
exactly two. A tree that is a single leaf is full. The file below defines
six functions, `is_full_a` to `is_full_f`. Each of them is supposed to
return whether the tree `t` is full, and each of them passes its two
examples. But only some of them are right for every tree.

Read the six functions and judge them. Below the functions, replace each
`"?"`:

- by `None`, if the function is right for every tree;
- by a tree for which the function returns the wrong answer, if it is not.

`wrong_a` belongs to `is_full_a`, `wrong_b` to `is_full_b`, and so on. Do
not change the six functions.

Decide by reading first. Ask what each function returns for a single leaf,
for a node with three or four branches, and for a tree in which only one
branch breaks the rule. Then you may call the functions at the prompt, to
test what you think.

A tree of yours has at most 10 nodes, and its labels do not matter. For a
function that is wrong, the tree with the fewest nodes earns all the
points. A tree that shows the mistake but has more nodes than it needs
earns a part of them.
"""


from sicp import tree, branches, is_leaf


def is_full_a(t):
    """Return whether the tree t is full.

    >>> is_full_a(tree(1, [tree(2), tree(3)]))
    True
    >>> is_full_a(tree(1, [tree(2), tree(3), tree(4)]))
    False
    """
    if is_leaf(t):
        return True
    if len(branches(t)) != 2:
        return False
    for b in branches(t):
        if not is_full_a(b):
            return False
        return True


def is_full_b(t):
    """Return whether the tree t is full.

    >>> is_full_b(tree(1, [tree(2), tree(3)]))
    True
    >>> is_full_b(tree(1, [tree(2), tree(3), tree(4)]))
    False
    """
    count = len(branches(t))
    return (count == 0 or count == 2) and all([is_full_b(b) for b in branches(t)])


def is_full_c(t):
    """Return whether the tree t is full.

    >>> is_full_c(tree(1, [tree(2), tree(3)]))
    True
    >>> is_full_c(tree(1, [tree(2), tree(3), tree(4)]))
    False
    """
    if len(branches(t)) != 2:
        return False
    return all([is_leaf(b) or is_full_c(b) for b in branches(t)])


def is_full_d(t):
    """Return whether the tree t is full.

    >>> is_full_d(tree(1, [tree(2), tree(3)]))
    True
    >>> is_full_d(tree(1, [tree(2), tree(3), tree(4)]))
    False
    """
    if len(branches(t)) == 1 or len(branches(t)) > 2:
        return False
    for b in branches(t):
        if not is_full_d(b):
            return False
    return True


def is_full_e(t):
    """Return whether the tree t is full.

    >>> is_full_e(tree(1, [tree(2), tree(3)]))
    True
    >>> is_full_e(tree(1, [tree(2), tree(3), tree(4)]))
    False
    """
    if len(branches(t)) % 2 == 1:
        return False
    return all([is_full_e(b) for b in branches(t)])


def is_full_f(t):
    """Return whether the tree t is full.

    >>> is_full_f(tree(1, [tree(2), tree(3)]))
    True
    >>> is_full_f(tree(1, [tree(2), tree(3), tree(4)]))
    False
    """
    if is_leaf(t):
        return True
    if len(branches(t)) != 2:
        return False
    for b in branches(t):
        result = is_full_f(b)
    return result


wrong_a = "?"
wrong_b = "?"
wrong_c = "?"
wrong_d = "?"
wrong_e = "?"
wrong_f = "?"
