# Week 8 Practice - Problem 8 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p08_trees_of_arithmetic.py

"""
# Trees of Arithmetic

An arithmetic expression can be stored as a tree. A number is a leaf with
the number as its label. A sum or a product is a tree with the label `"+"`
or `"*"`, and its branches are the expressions that are added or
multiplied. A tree with the label `"+"` or `"*"` has at least one branch.
The tree

```python
tree("+", [tree(1), tree("*", [tree(2), tree(3)]), tree(4)])
```

stands for 1 + 2 * 3 + 4. In Lisp the same expression is written
`(+ 1 (* 2 3) 4)`: the operator comes first, and it may have any number of
operands.

Write two functions.

- `evaluate(t)` returns the value of the expression that the tree `t`
  stands for, which is 11 for the tree above.
- `as_lisp(t)` returns the expression in Lisp notation, as a string. A
  number is written as `str` writes it. A sum or a product is written as
  an opening parenthesis, the operator, the operands, and a closing
  parenthesis, with one space before every operand.

The trees of the hidden tests have at most 300 nodes, and no leaf is more
than 100 steps below the root.

## Restrictions

- Your solution must be recursive.
- Do not use `eval`.
- Do not use `exec`.
"""


from sicp import tree, label, branches, is_leaf


def evaluate(t):
    """Return the value of the expression that the tree t stands for.

    >>> evaluate(tree("+", [tree(1), tree("*", [tree(2), tree(3)]), tree(4)]))
    11
    >>> evaluate(tree("*", [tree(2), tree("+", [tree(3), tree(4)])]))
    14
    >>> evaluate(tree(7))
    7
    """
    "*** YOUR CODE HERE ***"


def as_lisp(t):
    """Return the expression that the tree t stands for, in Lisp notation.

    >>> as_lisp(tree("+", [tree(1), tree("*", [tree(2), tree(3)]), tree(4)]))
    '(+ 1 (* 2 3) 4)'
    >>> as_lisp(tree(7))
    '7'
    """
    "*** YOUR CODE HERE ***"
