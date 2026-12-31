# Week 9 Practice - Problem 10 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_the_simplifier.py

"""
# Find and Fix: The Simplifier

`simplify(e)` is supposed to return an expression in a simpler form that
has the same value as the expression `e`, whatever the values of the
variables are. The expressions have the operators `"+"`, `"-"`, and `"*"`,
each with two operands, and their numbers are integers.

```python
def simplify(e):
    if is_number(e) or is_variable(e):
        return e
    op = operator(e)
    a, b = [simplify(part) for part in operands(e)]
    if is_number(a) and is_number(b):
        return lookup(op, OPERATORS)(a, b)
    if op in ("+", "-") and b == 0:
        return a
    if op in ("+", "-") and a == 0:
        return b
    if op == "*" and (a == 0 or b == 0):
        return 0
    if op == "*" and b == 1:
        return a
    if op == "*" and a == 1:
        return b
    return compound(op, a, b)
```

The function simplifies the two operands first. Then it tries its rules one
after the other, and the first rule that fits gives the result. One of the
rules is not a law of arithmetic, so for some expressions the result does
not have the value of `e`. Do two things.

1. Bind the name `counterexample` to a tuple `(e, env)`: an expression `e`
   and an association list `env` that gives every variable of `e` an
   integer, such that `simplify(e)` and `e` have different values. The
   expression has at most 10 numbers and variables.
2. Write `fixed_simplify(e)`. It follows the same rules in the same order,
   except that the wrong rule is applied only where it is a law of
   arithmetic. Where no rule fits, the result is the compound expression,
   as in `simplify`.

The functions of the lecture and the table of the three operators are
given. The expressions of the hidden tests have at most 300 numbers and
variables, and their operations are nested at most 100 deep.

## Restrictions

- Your solution must be recursive.
"""


from operator import add, sub, mul


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def compound(op, *args):
    """Return the compound expression with the operator op and the operands args."""
    return (op,) + args


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


def lookup(key, table):
    """Return the value that the association list table gives for key."""
    for k, value in table:
        if k == key:
            return value
    return None


OPERATORS = [("+", add), ("-", sub), ("*", mul)]

counterexample = (("+", "x", 0), [("x", 1)])


def fixed_simplify(e):
    """Return an expression in a simpler form that has the same value as e.

    >>> fixed_simplify(("+", ("*", 1, "x"), ("*", 0, "y")))
    'x'
    >>> fixed_simplify(("*", ("+", 2, 3), "x"))
    ('*', 5, 'x')
    >>> fixed_simplify(("-", "x", ("-", 4, 4)))
    'x'
    """
    "*** YOUR CODE HERE ***"
