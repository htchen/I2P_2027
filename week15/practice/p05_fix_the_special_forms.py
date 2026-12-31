# Week 15 Practice - Problem 5 - Fundamental (about 10 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_special_forms.py

"""
# Fix the Special Forms

`evaluate(e, env)` is a small evaluator. Expressions are nested tuples,
and `env` is a dictionary that binds names to values; `basic_env()`
returns a new one with the names `true` and `false` and a few primitive
functions, which take the list of their arguments.

A number is its own value, and a name has the value that `env` gives it.
Two kinds of combinations are special forms, and each has a rule of its
own that says which of its parts are evaluated.

- `("define", name, expression)`: the expression is evaluated, the name
  is bound to its value in `env`, and the value of the form is the name.
  The name itself is not evaluated.
- `("if", test, yes, no)`: the test is evaluated. If its value is not
  false, the value of the form is the value of `yes`, and `no` is not
  evaluated. If its value is false, the value of the form is the value
  of `no`, and `yes` is not evaluated. Only `False`, the value of the
  name `false`, is false: the number 0 is not.

For every other combination all parts are evaluated, and the first value
is called with the list of the others.

The function below was written from this description, and it has two
mistakes. Find them and repair them.
"""


def basic_env():
    """Return a new dictionary with true, false, and six primitives. (Given.)"""
    return {
        "true": True,
        "false": False,
        "+": sum,
        "-": lambda numbers: numbers[0] - numbers[1],
        "*": lambda numbers: numbers[0] * numbers[1],
        "/": lambda numbers: numbers[0] / numbers[1],
        "=": lambda numbers: numbers[0] == numbers[1],
        "<": lambda numbers: numbers[0] < numbers[1],
    }


def evaluate(e, env):
    """Return the value of the expression e; the dictionary env binds the names.

    >>> env = basic_env()
    >>> evaluate(("define", "x", ("+", 1, 2)), env)
    'x'
    >>> evaluate(("*", "x", "x"), env)
    9
    >>> evaluate(("if", ("=", "x", 3), ("/", 12, "x"), ("/", 12, 0)), env)
    4.0
    >>> negative, positive = ("define", "sign", -1), ("define", "sign", 1)
    >>> evaluate(("if", ("<", "x", 0), negative, positive), env)
    'sign'
    >>> evaluate("sign", env)
    1
    """
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env[e]
    if e[0] == "define":
        env[e[1]] = e[2]
        return e[1]
    if e[0] == "if":
        test, yes, no = [evaluate(part, env) for part in e[1:]]
        if test is not False:
            return yes
        return no
    function = evaluate(e[0], env)
    return function([evaluate(operand, env) for operand in e[1:]])
