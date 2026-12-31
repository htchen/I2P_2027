# Week 9 Practice - Problem 6 - Standard (about 14 minutes)
# Check the examples:  python3 -m doctest p06_conditions_and_local_names.py

"""
# Conditions and Local Names

The evaluator of the lecture looks the operator of a compound expression up
in the table `OPERATORS`, and applies the function that it finds to the
values of all the operands:

```python
def evaluate(e, env):
    if is_number(e):
        return e
    if is_variable(e):
        return lookup(e, env)
    function = lookup(operator(e), OPERATORS)
    arguments = [evaluate(part, env) for part in operands(e)]
    return function(*arguments)
```

Two useful kinds of expression do not fit this rule, because some of their
parts must not be evaluated.

- `("if", test, yes, no)` is a conditional expression. To evaluate it,
  evaluate `test` first. If its value is true, the value of the whole
  expression is the value of `yes`, and `no` is not evaluated at all.
  Otherwise it is the value of `no`, and `yes` is not evaluated at all.
- `("let", name, value, body)` gives a variable a value for a part of a
  formula. To evaluate it, evaluate the expression `value` in `env`. Then
  evaluate `body` in an environment in which the symbol `name` is bound to
  that value, and every other variable has the value that it has in `env`.
  If `env` has a value for `name` already, `body` sees the new one.

Write `evaluate(e, env)` with these two kinds of expression in addition to
the three of the lecture. The table below has two new rows for comparisons,
so a test can be written as `("<", "x", 0)` or as `("=", "x", "y")`.

```text
("if", ("<", "x", 0), ("-", 0, "x"), "x")          the absolute value of x
("let", "d", ("-", "x", "y"), ("*", "d", "d"))     the square of x - y
```

Expressions of all five kinds may be nested in each other. In the hidden
tests, every variable that must be evaluated has a value.

## Restrictions

- Your solution must be recursive.
- Do not use `eval`.
- Do not use `exec`.
"""


from operator import add, sub, mul, truediv, lt, eq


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


def lookup(key, table):
    """Return the value that the association list table gives for key.

    If no pair of the table has the key, return None.
    """
    for k, value in table:
        if k == key:
            return value
    return None


OPERATORS = [("+", add), ("-", sub), ("*", mul), ("/", truediv), ("<", lt), ("=", eq)]


def evaluate(e, env):
    """Return the value of the expression e; the association list env gives
    the values of its variables.

    >>> evaluate(("if", ("<", "x", 0), ("-", 0, "x"), "x"), [("x", -7)])
    7
    >>> evaluate(("let", "d", ("-", "x", "y"), ("*", "d", "d")), [("x", 7), ("y", 4)])
    9
    >>> evaluate(("if", ("=", "x", 0), 0, ("/", 6, "x")), [("x", 0)])
    0
    >>> evaluate(("let", "x", ("+", "x", 1), ("*", "x", 2)), [("x", 5)])
    12
    """
    "*** YOUR CODE HERE ***"
