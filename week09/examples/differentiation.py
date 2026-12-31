"""Week 9 example: symbolic differentiation.

deriv takes a formula and returns the formula of its derivative. It is
written in three layers: deriv knows the rules of differentiation; the
functions for sums, products, and powers know what these expressions are
made of, and their constructors simplify; compound, operator, and operands
know how an expression is stored.

The last part joins this week to Week 5: Newton's method needs the
derivative of a function, and deriv delivers it as a formula.

Run this file:    python3 differentiation.py

Before you run it, differentiate x ** 3 + 2 * x ** 2 on paper, twice.
"""

from operator import add, mul


def error(message):
    """Stop the program with the given message."""
    assert False, message


# Expressions: numbers, variables, and compound expressions.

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
    """Return the compound expression with the operator op and the operands args."""
    return (op,) + args


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


# Sums, products, and powers. The constructors simplify.

def is_sum(e):
    """Return True if the expression e is a sum."""
    return is_compound(e) and operator(e) == "+"


def addend(e):
    """Return the first term of the sum e."""
    return operands(e)[0]


def augend(e):
    """Return the second term of the sum e."""
    return operands(e)[1]


def make_sum(a, b):
    """Return the sum of the expressions a and b, in a simple form.

    >>> make_sum("x", 0), make_sum(2, 3), make_sum("x", 3)
    ('x', 5, ('+', 'x', 3))
    """
    if a == 0:
        return b
    if b == 0:
        return a
    if is_number(a) and is_number(b):
        return a + b
    return compound("+", a, b)


def is_product(e):
    """Return True if the expression e is a product."""
    return is_compound(e) and operator(e) == "*"


def multiplier(e):
    """Return the first factor of the product e."""
    return operands(e)[0]


def multiplicand(e):
    """Return the second factor of the product e."""
    return operands(e)[1]


def make_product(a, b):
    """Return the product of the expressions a and b, in a simple form.

    >>> make_product("x", 0), make_product(1, "x"), make_product("x", "y")
    (0, 'x', ('*', 'x', 'y'))
    """
    if a == 0 or b == 0:
        return 0
    if a == 1:
        return b
    if b == 1:
        return a
    if is_number(a) and is_number(b):
        return a * b
    return compound("*", a, b)


def is_power(e):
    """Return True if the expression e is a power."""
    return is_compound(e) and operator(e) == "**"


def base(e):
    """Return the base of the power e."""
    return operands(e)[0]


def exponent(e):
    """Return the exponent of the power e."""
    return operands(e)[1]


def make_power(u, n):
    """Return the expression u to the power of the number n, in a simple form.

    >>> make_power("x", 1), make_power("x", 0), make_power("x", 3)
    ('x', 1, ('**', 'x', 3))
    """
    if n == 0:
        return 1
    if n == 1:
        return u
    if is_number(u):
        return u ** n
    return compound("**", u, n)


# Programs on expressions.

def deriv(e, var):
    """Return the derivative of the expression e with respect to the variable var.

    >>> deriv(("+", ("**", "x", 2), ("*", 4, "x")), "x")
    ('+', ('*', 2, 'x'), 4)
    >>> deriv(("*", "x", "y"), "x")
    'y'
    """
    if is_number(e):
        return 0
    if is_variable(e):
        return 1 if e == var else 0
    if is_sum(e):
        return make_sum(deriv(addend(e), var), deriv(augend(e), var))
    if is_product(e):
        return make_sum(
            make_product(multiplier(e), deriv(multiplicand(e), var)),
            make_product(deriv(multiplier(e), var), multiplicand(e)))
    if is_power(e):
        return make_product(
            make_product(exponent(e), make_power(base(e), exponent(e) - 1)),
            deriv(base(e), var))
    return error(f"deriv has no rule for {e}")


def lookup(key, table):
    """Return the value that the association list table gives for key."""
    for k, value in table:
        if k == key:
            return value
    return None


OPERATORS = [("+", add), ("*", mul), ("**", pow)]


def evaluate(e, env):
    """Return the value of the expression e; env gives the values of its variables.

    >>> evaluate(("+", ("**", "x", 2), ("*", 4, "x")), [("x", 3)])
    21
    """
    if is_number(e):
        return e
    if is_variable(e):
        return lookup(e, env)
    function = lookup(operator(e), OPERATORS)
    arguments = [evaluate(part, env) for part in operands(e)]
    return function(*arguments)


def to_infix(e):
    """Return the expression e as a string with the operators in the middle.

    >>> to_infix(("+", ("**", "x", 2), ("*", 4, "x")))
    '((x ** 2) + (4 * x))'
    """
    if is_number(e) or is_variable(e):
        return str(e)
    left, right = operands(e)
    return f"({to_infix(left)} {operator(e)} {to_infix(right)})"


def deriv_n(e, var, n):
    """Return the n-th derivative of the expression e with respect to var.

    >>> deriv_n(("**", "x", 4), "x", 2)
    ('*', 4, ('*', 3, ('**', 'x', 2)))
    >>> deriv_n(("**", "x", 4), "x", 5)
    0
    """
    for _ in range(n):
        e = deriv(e, var)
    return e


def gradient(e, names):
    """Return the list of the derivatives of e with respect to each of names.

    >>> gradient(("*", "x", "y"), ["x", "y", "z"])
    ['y', 'x', 0]
    """
    return [deriv(e, name) for name in names]


def slope(g, x, dx=0.00001):
    """Return an approximation of the derivative of the function g at x."""
    return (g(x + dx) - g(x)) / dx


def as_function(e, var):
    """Return the function of one number that the expression e describes:
    the function takes a value for the variable var and returns the value
    of e. The expression has no other variable.

    >>> square = as_function(("*", "x", "x"), "x")
    >>> square(7)
    49
    """
    return lambda x: evaluate(e, [(var, x)])


def newton_root(e, var, guess):
    """Return a number x for which the value of the expression e is nearly
    0, by Newton's method: improve a guess x to x - f(x) / f'(x), where f'
    comes from deriv.

    >>> round(newton_root(("+", ("**", "x", 2), -2), "x", 1.0), 6)
    1.414214
    """
    f = as_function(e, var)
    df = as_function(deriv(e, var), var)
    x = guess
    while abs(f(x)) > 0.000000001:
        x = x - f(x) / df(x)
    return x


print("The rules at work")
for e in [("+", "x", 3), ("*", "x", "y"), ("**", "x", 3),
          ("*", ("*", "x", "y"), ("+", "x", 3)),
          ("**", ("+", ("*", 3, "x"), 1), 2)]:
    print("  d/dx", to_infix(e), "=", to_infix(deriv(e, "x")))

print()
print("Derivatives of derivatives")
p = ("+", ("**", "x", 3), ("*", 2, ("**", "x", 2)))
for n in range(5):
    print("  derivative", n, "of x ** 3 + 2 * x ** 2:", to_infix(deriv_n(p, "x", n)))

print()
print("One derivative for every variable")
area = ("*", "width", "height")
print("  the area:", to_infix(area))
print("  its gradient:", gradient(area, ["width", "height"]))

print()
print("A check with numbers")
big = ("*", ("*", "x", "y"), ("+", "x", 3))
exact = evaluate(deriv(big, "x"), [("x", 2), ("y", 5)])
nearly = slope(lambda x: evaluate(big, [("x", x), ("y", 5)]), 2)
print("  the formula at x = 2, y = 5:", exact)
print("  the numerical method there: ", round(nearly, 3))

print()
print("Newton's method with a derivative from deriv")
cube = ("+", ("**", "x", 3), -10)
print("  the formula:", to_infix(cube), "  its derivative:", to_infix(deriv(cube, "x")))
root = newton_root(cube, "x", 2.0)
print("  a root:", round(root, 6), "  its cube:", round(root ** 3, 6))
