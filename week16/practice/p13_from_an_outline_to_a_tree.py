# Week 16 Practice - Problem 13 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p13_from_an_outline_to_a_tree.py

"""
# From an Outline to a Tree

`outline` of the lecture turns a tree into a picture: every label on a
row of its own, and every branch two columns further to the right than
its tree.

```text
Ada
  Ben
    Dan
    Eve
  Cy
    Fay
```

This problem goes the other way. Write `tree_from_outline(lines)`.
`lines` is a list of strings, the rows of such an outline from top to
bottom, without the spaces at their ends. The function returns the tree,
made with `tree` of the module `sicp`. Every label of the tree is a
string.

- The first row holds the label of the root and does not begin with a
  space.
- A row that begins with two spaces more than the row of a tree is a
  branch of that tree, if no row between them begins with as few spaces
  as the tree, or with fewer.
- A label is not empty, and it has no space at its beginning or at its
  end. It may have spaces inside.

Every list of the tests is a correct outline of one tree. A tree may
have a few thousand branches, and its labels may be up to 150 levels
deep.

Turning a text that shows a structure into the structure itself is what
`read_from` did in Week 14. There the parentheses said where a part
begins and ends. Here the spaces at the beginning of a row say it, as
they do in a Python program.
"""


from sicp import tree, label, branches, is_leaf


def tree_from_outline(lines):
    """Return the tree that the rows of the outline describe.

    >>> tree_from_outline(["Ada", "  Ben", "  Cy"])
    tree('Ada', [tree('Ben'), tree('Cy')])
    >>> lines = ["Ada", "  Ben", "    Dan", "    Eve", "  Cy", "    Fay"]
    >>> staff = tree_from_outline(lines)
    >>> staff
    tree('Ada', [tree('Ben', [tree('Dan'), tree('Eve')]), tree('Cy', [tree('Fay')])])
    >>> [label(b) for b in branches(staff)]
    ['Ben', 'Cy']
    >>> tree_from_outline(["alone"])
    tree('alone')
    """
    "*** YOUR CODE HERE ***"
