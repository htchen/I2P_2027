# Week 15 Practice - Problem 3 - Fundamental (about 10 minutes)
# Check the examples:  python3 -m doctest p03_the_operator_is_an_expression.py

"""
# The Operator Is an Expression

In last week's calculator the operator of a combination was a symbol
that was looked up in a table of operators. In a language with names the
operator is an expression like every other part, and it is evaluated in
the same way. So the operator may be a name, and it may also be a
combination whose value is a function.

Write `evaluate(e, env)`, which returns the value of the expression `e`.
Expressions are the nested tuples of the lecture, and `env` is a
dictionary that binds names to values. There are three rules.

1. A number, an `int` or a `float`, is its own value.
2. A string is a name. Its value is `env[e]`.
3. A tuple is a combination. Evaluate all its parts from left to right,
   the first one too. The first value is a function of Python: call it
   with the other values as its arguments, and return what it returns.

The combinations of the tests have at least one part, and every name
that is evaluated is a key of `env`. A function of `env` takes its
arguments one by one, as `lambda a, b: a + b` does. Week 9 has shown how
the items of a list become the arguments of a call:
`function(*arguments)`.
"""


def evaluate(e, env):
    """Return the value of the expression e; the dictionary env binds the names.

    >>> env = {"x": 3, "add": lambda a, b: a + b, "inc": lambda n: n + 1,
    ...        "twice": lambda f: lambda x: f(f(x))}
    >>> evaluate(("add", "x", 4), env)
    7
    >>> evaluate(("add", ("inc", "x"), ("add", 1, 2)), env)
    7
    >>> evaluate((("twice", "inc"), "x"), env)
    5
    >>> evaluate(((("twice", "twice"), "inc"), 0), env)
    4
    """
    "*** YOUR CODE HERE ***"
