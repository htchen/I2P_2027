"""Week 9 example: algebraic expressions as data.

An expression is a number, a variable (a symbol such as "x"), or a compound
expression: a tuple with an operator in front of its operands, as in Lisp.
A function on expressions has one case for each kind of expression, and it
calls itself on the operands.

The functions of this file take an expression and return a list (atoms), a
string (to_lisp, to_infix), a number (evaluate), or another expression
(substitute, mirror, partly).

Run this file:    python3 expressions.py

Before you run it: how do you write the expression
("-", ("*", "b", "b"), ("*", 4, ("*", "a", "c"))) on paper?
"""

from math import sqrt
from operator import add, sub, mul, truediv


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def is_compound(e):
    """Return True if the expression e is a compound expression."""
    return isinstance(e, tuple)


def compound(op, *args):
    """Return the compound expression with the operator op and the operands args.

    >>> compound("+", compound("*", "x", "y"), 3)
    ('+', ('*', 'x', 'y'), 3)
    """
    return (op,) + args


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


def atoms(e):
    """Return the list of the numbers and the variables of the expression e.

    >>> atoms(("+", ("*", "x", "y"), 3))
    ['x', 'y', 3]
    """
    if is_number(e) or is_variable(e):
        return [e]
    result = []
    for part in operands(e):
        result = result + atoms(part)
    return result


def to_lisp(e):
    """Return the expression e as a string in the notation of Lisp.

    >>> to_lisp(("+", ("*", "x", "y"), 3))
    '(+ (* x y) 3)'
    """
    if is_number(e) or is_variable(e):
        return str(e)
    parts = [operator(e)] + [to_lisp(part) for part in operands(e)]
    return "(" + " ".join(parts) + ")"


def to_infix(e):
    """Return the expression e as a string with the operators in the middle.
    An operator with one operand is written as a function call.

    >>> to_infix(("+", ("*", "x", "y"), 3))
    '((x * y) + 3)'
    >>> to_infix(("sqrt", ("+", "x", 1)))
    'sqrt((x + 1))'
    """
    if is_number(e) or is_variable(e):
        return str(e)
    if len(operands(e)) == 1:
        return f"{operator(e)}({to_infix(operands(e)[0])})"
    left, right = operands(e)
    return f"({to_infix(left)} {operator(e)} {to_infix(right)})"


def lookup(key, table):
    """Return the value that the association list table gives for key.

    If no pair of the table has the key, return None.
    """
    for k, value in table:
        if k == key:
            return value
    return None


def is_bound(name, env):
    """Return True if the association list env has a value for the name."""
    return name in [k for k, value in env]


OPERATORS = [("+", add), ("-", sub), ("*", mul), ("/", truediv), ("sqrt", sqrt)]


def evaluate(e, env):
    """Return the value of the expression e.

    The association list env gives the values of the variables of e.

    >>> evaluate(("+", ("*", "x", "y"), 3), [("x", 5), ("y", 2)])
    13
    >>> evaluate(("sqrt", ("+", "x", 11)), [("x", 5)])
    4.0
    """
    if is_number(e):
        return e
    if is_variable(e):
        return lookup(e, env)
    function = lookup(operator(e), OPERATORS)
    arguments = [evaluate(part, env) for part in operands(e)]
    return function(*arguments)


def substitute(e, name, value):
    """Return the expression e with value in the place of the variable name.

    >>> substitute(("+", ("*", "x", "y"), 3), "x", ("+", "a", 1))
    ('+', ('*', ('+', 'a', 1), 'y'), 3)
    """
    if is_number(e):
        return e
    if is_variable(e):
        return value if e == name else e
    parts = [substitute(part, name, value) for part in operands(e)]
    return compound(operator(e), *parts)


def mirror(e):
    """Return the expression e with the operands of every compound
    expression in the opposite order.

    >>> mirror(("-", ("*", "x", 2), "y"))
    ('-', 'y', ('*', 2, 'x'))
    """
    if is_number(e) or is_variable(e):
        return e
    parts = [mirror(part) for part in operands(e)]
    return compound(operator(e), *parts[::-1])


def partly(e, env):
    """Return the expression e after everything is computed that env allows.

    A variable that has a value in env is replaced by the value, and a
    compound expression whose operands are all numbers is replaced by its
    value. What is left is an expression in the other variables.

    >>> partly(("+", ("*", "x", "y"), ("*", 2, 3)), [("x", 5)])
    ('+', ('*', 5, 'y'), 6)
    >>> partly(("+", ("*", "x", "y"), 3), [("x", 5), ("y", 2)])
    13
    """
    if is_number(e):
        return e
    if is_variable(e):
        return lookup(e, env) if is_bound(e, env) else e
    parts = [partly(part, env) for part in operands(e)]
    if all([is_number(part) for part in parts]):
        return lookup(operator(e), OPERATORS)(*parts)
    return compound(operator(e), *parts)


def table_of_values(e, name, numbers):
    """Return the list of the pairs (x, value of e when the variable name
    is x), for every x of the sequence numbers.

    >>> table_of_values(("*", "x", "x"), "x", range(4))
    [(0, 0), (1, 1), (2, 4), (3, 9)]
    """
    return [(x, evaluate(e, [(name, x)])) for x in numbers]


e = ("+", ("*", "x", "y"), 3)
print("An expression is a value")
print("  the tuple:", e)
print("  its operator:", operator(e), "  its operands:", operands(e))
print("  its atoms:", atoms(e))
print("  in the notation of Lisp:", to_lisp(e))
print("  in the usual notation:", to_infix(e))

print()
print("Its value depends on the environment")
for env in [[("x", 5), ("y", 2)], [("x", 1), ("y", 1)], [("x", 0.5), ("y", 4)]]:
    print("  with", env, "the value is", evaluate(e, env))

print()
print("The discriminant of a quadratic equation")
disc = ("-", ("*", "b", "b"), ("*", 4, ("*", "a", "c")))
root = ("/", ("+", ("-", 0, "b"), ("sqrt", disc)), ("*", 2, "a"))
print("  disc:", to_infix(disc))
print("  root:", to_infix(root))
coefficients = [("a", 1), ("b", -3), ("c", 2)]
print("  for x * x - 3 * x + 2, disc is", evaluate(disc, coefficients),
      "and the root is", evaluate(root, coefficients))

print()
print("Functions that return expressions")
print("  x replaced by (a + 1):", to_infix(substitute(e, "x", ("+", "a", 1))))
print("  x replaced by 5:      ", to_infix(substitute(e, "x", 5)))
difference = ("-", ("*", "x", 2), "y")
print("  mirror of", to_infix(difference), "is", to_infix(mirror(difference)))
env = [("x", 5), ("y", 2)]
print("  their values:", evaluate(difference, env), "and",
      evaluate(mirror(difference), env))

print()
print("Evaluating as far as possible")
print("  disc with a = 1 and c = 2:",
      to_infix(partly(disc, [("a", 1), ("c", 2)])))
print("  disc with a = 1, b = -3 and c = 2:", partly(disc, coefficients))

print()
print("A table of values of x * x - 3 * x + 2")
quadratic = substitute(substitute(substitute(
    ("+", ("*", "a", ("*", "x", "x")), ("+", ("*", "b", "x"), "c")),
    "a", 1), "b", -3), "c", 2)
print("  the expression:", to_infix(quadratic))
for x, value in table_of_values(quadratic, "x", range(5)):
    print("  x =", x, "  value =", value)
