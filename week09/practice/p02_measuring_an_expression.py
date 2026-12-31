# Week 9 Practice - Problem 2 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p02_measuring_an_expression.py

"""
# Measuring an Expression

An expression is a number, a variable, or a compound expression: a tuple
with an operator in front of its operands, as in the lecture. An operator
may have one operand or several, as in `("sqrt", "x")` and
`("max", "x", "y", 4)`.

Write two functions that measure an expression.

- `operations(e)` returns the number of operations of the expression `e`:
  the number of compound expressions in `e`, and `e` itself counts if it is
  one.
- `depth(e)` returns how deep the operations of `e` are nested. The depth
  of a number or of a variable is 0. The depth of a compound expression is
  one more than the largest depth among its operands.

The expression `("+", ("*", "x", "y"), 3)` has 2 operations, and its depth
is 2.

The functions of the lecture that tell the kinds of expression apart and
that take a compound expression apart are given. Work with them: your own
functions need no indexing. Some of the hidden tests replace `operator`
and `operands` by the functions of another representation.

The expressions of the hidden tests have at most 300 numbers and variables,
and their depth is at most 100.

## Restrictions

- Your solution must be recursive.
- Do not use indexing or slicing.
"""


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def is_compound(e):
    """Return True if the expression e is a compound expression."""
    return isinstance(e, tuple)


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


def operations(e):
    """Return the number of operations of the expression e.

    >>> operations(("+", ("*", "x", "y"), 3))
    2
    >>> operations(("max", "x", "y", 4))
    1
    >>> operations("x")
    0
    """
    "*** YOUR CODE HERE ***"


def depth(e):
    """Return how deep the operations of the expression e are nested.

    >>> depth(("+", ("*", "x", "y"), 3))
    2
    >>> depth(("max", "x", "y", 4))
    1
    >>> depth(7)
    0
    """
    "*** YOUR CODE HERE ***"
