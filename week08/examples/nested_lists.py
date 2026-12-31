"""Week 8 example: nested lists as trees.

An item of a linked list may be a linked list. Such a nested list is a tree
whose atoms, the values that are not lists, sit at the ends of the
branches. A function on a nested list has three cases: the empty list, an
atom, and a pair, for which it calls itself on the first part and on the
rest.

Run this file:    python3 nested_lists.py
The file sicp.py must be in the same folder.

Name the three cases in each function. Then build a nested list of your own
at the bottom of the file and run it again.
"""

from sicp import pair, first, rest, nil, is_nil, is_pair, llist, show


def count_atoms(x):
    """Return the number of atoms of the nested list x.

    >>> count_atoms(llist(llist(1, 2), 3, 4))
    4
    >>> count_atoms(nil)
    0
    """
    if is_nil(x):
        return 0
    if not is_pair(x):
        return 1
    return count_atoms(first(x)) + count_atoms(rest(x))


def depth(x):
    """Return how deeply the lists of x are nested: 0 for an atom, 1 for a
    list of atoms, and so on.

    >>> depth(llist(1, 2))
    1
    >>> depth(llist(1, llist(2, llist(3))))
    3
    >>> depth(5)
    0
    """
    if not is_pair(x):
        return 0
    return max(1 + depth(first(x)), depth(rest(x)))


def scale_nested(x, factor):
    """Return a nested list like x in which every atom is multiplied by factor.

    >>> show(scale_nested(llist(llist(1, 2), 3, 4), 10))
    '((10 20) 30 40)'
    """
    if is_nil(x):
        return nil
    if not is_pair(x):
        return x * factor
    return pair(scale_nested(first(x), factor), scale_nested(rest(x), factor))


def map_nested(f, x):
    """Return a nested list like x in which f has been applied to every atom.

    A variation: scale_nested with the operation as an argument.

    >>> show(map_nested(lambda a: a * a, llist(1, llist(2, 3))))
    '(1 (4 9))'
    """
    if is_nil(x):
        return nil
    if not is_pair(x):
        return f(x)
    return pair(map_nested(f, first(x)), map_nested(f, rest(x)))


def append(s, t):
    """Return a linked list of the items of s followed by the items of t.

    >>> show(append(llist(1, 2), llist(3)))
    '(1 2 3)'
    """
    if is_nil(s):
        return t
    return pair(first(s), append(rest(s), t))


def flatten(x):
    """Return a linked list of the atoms of the nested list x, in order.

    >>> show(flatten(llist(llist(1, 2), 3, 4)))
    '(1 2 3 4)'
    >>> show(flatten(llist(1, llist(2, llist(3, 4)), 5)))
    '(1 2 3 4 5)'
    """
    if is_nil(x):
        return nil
    if not is_pair(x):
        return llist(x)
    return append(flatten(first(x)), flatten(rest(x)))


def total(x):
    """Return the sum of the atoms of the nested list of numbers x.

    A variation of count_atoms: an atom counts with its value.

    >>> total(llist(llist(1, 2), 3, 4))
    10
    """
    if is_nil(x):
        return 0
    if not is_pair(x):
        return x
    return total(first(x)) + total(rest(x))


x = llist(llist(1, 2), 3, 4)

print("A list inside a list")
print("  as pairs:        ", x)
print("  in Lisp notation:", show(x))
print("  atoms:", count_atoms(x), "  depth:", depth(x), "  sum:", total(x))

print()
print("New nested lists with the same shape")
print("  scale_nested(x, 10):      ", show(scale_nested(x, 10)))
print("  map_nested(square, x):    ", show(map_nested(lambda a: a * a, x)))
print("  x is unchanged:           ", show(x))

print()
print("The atoms in one flat list")
deep = llist(1, llist(2, llist(3, llist(4, 5)), 6), llist(7))
print("  the list:", show(deep), "  depth:", depth(deep))
print("  flatten: ", show(flatten(deep)))

print()
print("A Lisp expression is a nested list")
expression = llist("+", llist("*", 2, 3), 4)
print("  ", show(expression), "has", count_atoms(expression), "atoms")
