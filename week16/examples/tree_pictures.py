"""Week 16 example: pictures of data.

In Week 8 the function print_tree printed a tree as an outline. A printed
outline is gone as soon as it is on the screen: no program can put two of
them side by side. Here outline(t) returns the outline as a picture, and a
picture is a value that every function of pictures.py accepts.

The file shows three things.

- outline(t): the outline of Week 8, as a picture.
- drawing(t): the tree as the notes have drawn trees since Week 1, with
  the label above and the branches side by side.
- as_tree(e): the tree of an expression of Weeks 9 and 14. With it every
  function on trees works on expressions.

Each of the three is the recursion on trees of Week 8. Not one of them
has a parameter that says how deep it is or how far to the right: the
picture of a branch is complete in itself, and moving it is one call of
beside.

Run this file:    python3 tree_pictures.py

Before you run it: drawing puts the label in the middle above its
branches. For the leaves 1, 2, and 3 below the label "+", in which
column stands the "+"? And how wide is the drawing of
("*", ("+", "x", 3), ("-", "y", 1))?
"""

from functools import reduce

from pictures import above, beside, blank, flip, framed, indented, picture, show, width
from sicp import branches, is_leaf, label, tree


def print_tree(t, indent=0):
    """Print the labels of t, one on a line, each branch below its tree
    and two spaces further to the right. This is the function of Week 8.

    >>> print_tree(tree("+", [tree(1), tree("*", [tree(2), tree(3)])]))
    +
      1
      *
        2
        3
    """
    print("  " * indent + str(label(t)))
    for b in branches(t):
        print_tree(b, indent + 1)


def outline(t):
    """Return a picture of the tree t: every branch stands below the label
    of its tree and two columns further to the right.

    >>> outline(tree("+", [tree(1), tree("*", [tree(2), tree(3)])]))
    ('+    ', '  1  ', '  *  ', '    2', '    3')
    >>> outline(tree("alone"))
    ('alone',)
    """
    top = picture(str(label(t)))
    if is_leaf(t):
        return top
    below = reduce(above, [outline(b) for b in branches(t)])
    return above(top, beside(blank(2, 1), below))


def centred(p, w):
    """Return the picture p in the middle of a picture that is w columns wide.

    If the space cannot be divided evenly, the right side gets one column more.

    >>> centred(picture("ab"), 6), centred(picture("ab"), 5), centred(picture("ab"), 2)
    (('  ab  ',), (' ab  ',), ('ab',))
    """
    left = (w - width(p)) // 2
    right = w - width(p) - left
    return beside(blank(left, 1), beside(p, blank(right, 1)))


def drawing(t):
    """Return a picture of the tree t: the label stands in the middle above
    the branches, and the branches stand side by side with one column between.

    >>> show(drawing(tree("+", [tree(1), tree(2), tree(3)])))
      +
    1 2 3
    >>> show(drawing(tree("+", [tree(1), tree("*", [tree(2), tree(3)])])))
      +
    1  *
      2 3
    """
    top = picture(str(label(t)))
    if is_leaf(t):
        return top
    below = reduce(lambda p, q: beside(p, beside(blank(1, 1), q)),
                   [drawing(b) for b in branches(t)])
    w = max(width(top), width(below))
    return above(centred(top, w), centred(below, w))


def as_tree(e):
    """Return the tree of the expression e.

    An expression is a number, a string, or a tuple of an operator and its
    operands.

    >>> as_tree(("+", 1, ("*", 2, 3)))
    tree('+', [tree(1), tree('*', [tree(2), tree(3)])])
    >>> as_tree("x")
    tree('x')
    """
    if not isinstance(e, tuple):
        return tree(e)
    return tree(e[0], [as_tree(operand) for operand in e[1:]])


def count_leaves(t):
    """Return the number of leaves of the tree t.

    >>> count_leaves(as_tree(("+", 1, ("*", 2, 3))))
    3
    """
    if is_leaf(t):
        return 1
    return sum([count_leaves(b) for b in branches(t)])


staff = tree("Ada", [tree("Ben", [tree("Dan"), tree("Eve")]),
                     tree("Cy", [tree("Fay")])])

print("1. An outline that is printed, and an outline that is a value")
print("    print_tree(staff) prints, and returns None:")
print_tree(staff)
print("    outline(staff) returns a picture, so it can be combined:")
show(indented(beside(framed(outline(staff)), framed(flip(outline(staff))))))

print()
print("2. The same tree, drawn with its branches side by side")
show(indented(drawing(staff)))
print("    and with a frame around every part, to show how it is built:")
show(indented(framed(beside(framed(drawing(branches(staff)[0])),
                            framed(drawing(branches(staff)[1]))))))

print()
print("3. The tree of an expression")
e = ("*", ("+", "x", 3), ("-", "y", 1))
print("    e =", e)
print("    as_tree(e) =", as_tree(e))
print("    outline and drawing of as_tree(e), side by side:")
show(indented(beside(outline(as_tree(e)), beside(blank(4, 1), drawing(as_tree(e))))))
print("    It has", count_leaves(as_tree(e)), "leaves: a function on trees works on")
print("    expressions too.")

print()
print("4. A deeper expression")
deep = ("+", ("*", 2, ("-", "a", "b")), ("max", 1, 2, 3), ("-", ("+", "c", 4)))
print("    deep =", deep)
show(indented(drawing(as_tree(deep))))
