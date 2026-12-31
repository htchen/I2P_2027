# Week 9 Practice - Problem 5 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_variables.py

"""
# Fix the Variables

`variables(e)` should return the list of the different variables of the
expression `e`. Every variable is in the list once, and the variables are
in the order in which they first appear in `e`, from left to right.

An expression is a number, a variable, or a compound expression: a tuple
with an operator in front of its operands, as in the lecture. The place
decides what a symbol is. The first item of a compound expression is its
operator, and every other symbol is a variable, whatever its name is.

For most expressions the function below returns a list that holds symbols
which are not variables of the expression. Find the mistake and repair it.

## Restrictions

- Your solution must be recursive.
"""


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


def variables(e):
    """Return the list of the different variables of the expression e, in
    the order of their first appearance.

    >>> variables(("+", ("*", "x", "y"), ("*", "x", 3)))
    ['x', 'y']
    >>> variables(("sqrt", ("+", "b", "a")))
    ['b', 'a']
    >>> variables(7)
    []
    """
    if is_number(e):
        return []
    if is_variable(e):
        return [e]
    result = []
    for part in e:
        for name in variables(part):
            if name not in result:
                result = result + [name]
    return result
