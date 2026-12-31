# Week 14 Practice - Problem 6 - Standard (about 14 minutes)
# Check the examples:  python3 -m doctest p06_the_usual_notation.py

"""
# The Usual Notation

An expression of this problem is a number, or a tuple `(op, left, right)`
of an operator, which is one of the strings `"+"`, `"-"`, `"*"`, `"/"`,
and two operands, which are expressions.

Write `to_infix(e)`, which returns the expression `e` as a string in the
usual notation of arithmetic, with each operator between its operands. A
number is written as `str` writes it. A combination is written as its
left operand, a space, the operator, a space, and its right operand.

Parentheses are written only where the usual rules need them. An operand
gets parentheses around it if it is a combination, and one of these two
things is true:

- its operator is `+` or `-`, and the operator of the combination around
  it is `*` or `/`;
- it is the right operand, and its operator and the operator of the
  combination around it are both of `+` and `-`, or both of `*` and `/`.

Every other operand is written without parentheses. With these rules the
string means the same computation as the tuple: `10 - (4 - 1)` keeps its
parentheses, and `(10 - 4) - 1` is written as `10 - 4 - 1`.
"""


# Define your helper functions here.


def to_infix(e):
    """Return the expression e as a string in the usual notation.

    >>> to_infix(("+", 1, ("*", 2, 3)))
    '1 + 2 * 3'
    >>> to_infix(("*", ("+", 1, 2), 3))
    '(1 + 2) * 3'
    >>> to_infix(("-", 10, ("-", 4, 1)))
    '10 - (4 - 1)'
    >>> to_infix(("-", ("-", 10, 4), 1))
    '10 - 4 - 1'
    >>> to_infix(7)
    '7'
    """
    "*** YOUR CODE HERE ***"
