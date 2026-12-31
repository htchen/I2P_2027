"""Week 9 example: one program, three notations.

deriv and evaluate never look into a tuple. Three functions know where the
operator of a compound expression stands: compound, operator, and operands.
In this file the three functions are packed into a tuple, a notation, and
the functions deriv and evaluate are made for a notation by make_deriv and
make_evaluate. So the same rules work on formulas in the notation of Lisp,
on formulas with the operator in the middle, and on formulas with the
operator at the end.

A function that makes functions is an idea of Week 5, and a notation is an
abstraction barrier of Week 6 that is passed around as a value.

Run this file:    python3 notations.py

Before you run it, write x * y + 3 as a tuple in each of the three
notations.
"""

from operator import add, mul


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


# Three notations. Each is a tuple (compound, operator, operands).

def prefix_compound(op, a, b):
    """Return the expression with the operator in front: ("+", a, b)."""
    return (op, a, b)


def prefix_operator(e):
    """Return the operator of ("+", a, b)."""
    return e[0]


def prefix_operands(e):
    """Return the two operands of ("+", a, b)."""
    return (e[1], e[2])


def infix_compound(op, a, b):
    """Return the expression with the operator in the middle: (a, "+", b)."""
    return (a, op, b)


def infix_operator(e):
    """Return the operator of (a, "+", b)."""
    return e[1]


def infix_operands(e):
    """Return the two operands of (a, "+", b)."""
    return (e[0], e[2])


def postfix_compound(op, a, b):
    """Return the expression with the operator at the end: (a, b, "+")."""
    return (a, b, op)


def postfix_operator(e):
    """Return the operator of (a, b, "+")."""
    return e[2]


def postfix_operands(e):
    """Return the two operands of (a, b, "+")."""
    return (e[0], e[1])


PREFIX = (prefix_compound, prefix_operator, prefix_operands)
INFIX = (infix_compound, infix_operator, infix_operands)
POSTFIX = (postfix_compound, postfix_operator, postfix_operands)


def make_deriv(notation):
    """Return the function deriv for expressions in the given notation.

    >>> deriv = make_deriv(PREFIX)
    >>> deriv(("*", "x", ("+", "x", 3)), "x")
    ('+', 'x', ('+', 'x', 3))
    >>> deriv = make_deriv(INFIX)
    >>> deriv(("x", "*", ("x", "+", 3)), "x")
    ('x', '+', ('x', '+', 3))
    """
    compound, operator, operands = notation

    def make_sum(a, b):
        if a == 0:
            return b
        if b == 0:
            return a
        if is_number(a) and is_number(b):
            return a + b
        return compound("+", a, b)

    def make_product(a, b):
        if a == 0 or b == 0:
            return 0
        if a == 1:
            return b
        if b == 1:
            return a
        if is_number(a) and is_number(b):
            return a * b
        return compound("*", a, b)

    def deriv(e, var):
        if is_number(e):
            return 0
        if is_variable(e):
            return 1 if e == var else 0
        u, v = operands(e)
        if operator(e) == "+":
            return make_sum(deriv(u, var), deriv(v, var))
        assert operator(e) == "*", f"deriv has no rule for {e}"
        return make_sum(make_product(u, deriv(v, var)),
                        make_product(deriv(u, var), v))

    return deriv


def make_evaluate(notation):
    """Return the function evaluate for expressions in the given notation.

    >>> evaluate = make_evaluate(POSTFIX)
    >>> evaluate((("x", "y", "*"), 3, "+"), [("x", 5), ("y", 2)])
    13
    """
    compound, operator, operands = notation

    def value_of(name, env):
        return [value for key, value in env if key == name][0]

    def evaluate(e, env):
        if is_number(e):
            return e
        if is_variable(e):
            return value_of(e, env)
        left, right = [evaluate(part, env) for part in operands(e)]
        return add(left, right) if operator(e) == "+" else mul(left, right)

    return evaluate


def translate(e, source, target):
    """Return the expression e of the notation source in the notation target.

    >>> translate(("+", ("*", "x", "y"), 3), PREFIX, INFIX)
    (('x', '*', 'y'), '+', 3)
    >>> translate((("x", "*", "y"), "+", 3), INFIX, POSTFIX)
    (('x', 'y', '*'), 3, '+')
    """
    if is_number(e) or is_variable(e):
        return e
    operator, operands = source[1], source[2]
    compound = target[0]
    left, right = [translate(part, source, target) for part in operands(e)]
    return compound(operator(e), left, right)


def text(e):
    """Return the tuple e as a string without commas and quotation marks.

    >>> text(("+", ("*", "x", "y"), 3))
    '(+ (* x y) 3)'
    >>> text((("x", "y", "*"), 3, "+"))
    '((x y *) 3 +)'
    """
    if isinstance(e, tuple):
        return "(" + " ".join([text(part) for part in e]) + ")"
    return str(e)


formula = ("*", ("*", "x", "y"), ("+", "x", 3))
env = [("x", 2), ("y", 5)]

print("One formula in three notations")
for name, notation in [("prefix", PREFIX), ("infix", INFIX), ("postfix", POSTFIX)]:
    print("  " + name + ":", text(translate(formula, PREFIX, notation)))

print()
print("Its derivative, by the same rules each time")
for name, notation in [("prefix", PREFIX), ("infix", INFIX), ("postfix", POSTFIX)]:
    deriv = make_deriv(notation)
    evaluate = make_evaluate(notation)
    e = translate(formula, PREFIX, notation)
    d = deriv(e, "x")
    print("  " + name + ":", text(d), "  value for x = 2, y = 5:", evaluate(d, env))

print()
print("Translating a derivative gives the derivative of the translation")
d_prefix = make_deriv(PREFIX)(formula, "x")
d_infix = make_deriv(INFIX)(translate(formula, PREFIX, INFIX), "x")
print("  ", translate(d_prefix, PREFIX, INFIX) == d_infix)

print()
print("There and back again")
there = translate(formula, PREFIX, POSTFIX)
back = translate(there, POSTFIX, PREFIX)
print("  ", text(formula), "->", text(there), "->", text(back))
