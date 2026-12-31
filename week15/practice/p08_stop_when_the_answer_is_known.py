# Week 15 Practice - Problem 8 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p08_stop_when_the_answer_is_known.py

"""
# Stop When the Answer Is Known

`not` is a primitive function of the small Lisp: it always needs the
value of its operand. `and` and `or` cannot be primitive functions,
because they stop as soon as the answer is known and leave the rest of
their operands alone. That makes them special forms.

The file gives you a small evaluator, `evaluate(e, env)`. Expressions
are nested tuples, `env` is a dictionary, and `basic_env()` returns a
new one. When the first part of a combination is a key of the dictionary
`SPECIAL_FORMS`, the evaluator hands the whole form and the environment
to the function that stands there. Write the two functions that the last
lines of the file put into that dictionary.

- `eval_and(e, env)` evaluates the form `("and", e1, e2, ...)`. The
  operands are evaluated from left to right. As soon as one of them has
  the value false, the value of the form is false, and the operands
  after it are not evaluated. If none is false, the value of the form is
  the value of the last operand. `(and)` without operands is true.
- `eval_or(e, env)` evaluates the form `("or", e1, e2, ...)`. The
  operands are evaluated from left to right. As soon as one of them has
  a value that is not false, that value is the value of the form, and
  the operands after it are not evaluated. If all are false, the value
  of the form is false. `(or)` without operands is false.

Only `False`, the value of the name `false`, is false. Every other value
counts as true, also 0 and the empty list. No operand is evaluated more
than once.
"""


SPECIAL_FORMS = {}


def evaluate(e, env):
    """Return the value of the expression e; the dictionary env binds the names.
    (Given.)"""
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env[e]
    if e[0] in SPECIAL_FORMS:
        return SPECIAL_FORMS[e[0]](e, env)
    function = evaluate(e[0], env)
    return function([evaluate(operand, env) for operand in e[1:]])


def basic_env():
    """Return a new dictionary with true, false, nil, and five primitives. (Given.)"""
    return {
        "true": True,
        "false": False,
        "nil": (),
        "+": sum,
        "/": lambda numbers: numbers[0] / numbers[1],
        "=": lambda numbers: numbers[0] == numbers[1],
        "<": lambda numbers: numbers[0] < numbers[1],
        "not": lambda values: values[0] is False,
    }


def eval_and(e, env):
    """Return the value of the form e, which is ("and", e1, e2, ...).

    >>> env = basic_env()
    >>> evaluate(("and", ("<", 1, 2), ("<", 2, 3)), env)
    True
    >>> evaluate(("and", ("<", 1, 2), ("+", 3, 4)), env)
    7
    >>> evaluate(("and", ("<", 2, 1), ("/", 1, 0)), env)
    False
    """
    "*** YOUR CODE HERE ***"


def eval_or(e, env):
    """Return the value of the form e, which is ("or", e1, e2, ...).

    >>> env = basic_env()
    >>> evaluate(("or", ("<", 2, 1), ("<", 2, 3)), env)
    True
    >>> evaluate(("or", ("+", 3, 4), ("/", 1, 0)), env)
    7
    >>> evaluate(("or", ("<", 2, 1), ("and", ("<", 1, 2), 0)), env)
    0
    """
    "*** YOUR CODE HERE ***"


SPECIAL_FORMS["and"] = eval_and
SPECIAL_FORMS["or"] = eval_or
