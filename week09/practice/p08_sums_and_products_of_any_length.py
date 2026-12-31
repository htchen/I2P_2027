# Week 9 Practice - Problem 8 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p08_sums_and_products_of_any_length.py

"""
# Sums and Products of Any Length

In the lecture a sum has two terms, and a product has two factors. Lisp is
less strict, and so are people: `("+", "x", "y", 3)` is x + y + 3, and
`("*", 2, "x", "y")` is 2 * x * y.

`deriv` can differentiate such expressions, and not one line of `deriv`
must change for it. It is enough to read a long sum in the right way: as
the first term plus the sum of the other terms.

- `addend(e)` is the first term of the sum `e`, as before.
- `augend(e)` is the rest of the sum `e`. If the sum has two terms, the
  augend is the second term, as before. If it has more, the augend is the
  sum of all the terms but the first: the augend of `("+", "x", "y", 3)` is
  `("+", "y", 3)`.
- `multiplier(e)` and `multiplicand(e)` are the same for a product.

Write `augend(e)` and `multiplicand(e)`. Everything else is given, and
`deriv` is the function of the lecture, word for word. A sum has at least
two terms, and a product has at least two factors.

Build an expression with `compound`, and take one apart with `operator`
and `operands`. Some of the hidden tests replace these three functions by
those of another representation, in which the operators stand between the
operands, as in `("x", "+", "y", "+", 3)`. The sums and products of the
hidden tests have at most 100 terms or factors.
"""


def error(message):
    """Stop the program with the given message."""
    assert False, message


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


def is_sum(e):
    """Return True if the expression e is a sum."""
    return is_compound(e) and operator(e) == "+"


def addend(e):
    """Return the first term of the sum e."""
    return operands(e)[0]


def augend(e):
    """Return the sum e without its first term.

    >>> augend(("+", "x", "y"))
    'y'
    >>> augend(("+", "x", "y", 3))
    ('+', 'y', 3)
    """
    "*** YOUR CODE HERE ***"


def make_sum(a, b):
    """Return the sum of the expressions a and b, in a simple form."""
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
    """Return the product e without its first factor.

    >>> multiplicand(("*", 2, "x"))
    'x'
    >>> multiplicand(("*", 2, "x", "y"))
    ('*', 'x', 'y')
    """
    "*** YOUR CODE HERE ***"


def make_product(a, b):
    """Return the product of the expressions a and b, in a simple form."""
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
    """Return the derivative of the expression e with respect to the variable var.

    >>> deriv(("*", "x", "y", ("+", "x", 3)), "x")
    ('+', ('*', 'x', 'y'), ('*', 'y', ('+', 'x', 3)))
    >>> deriv(("+", "x", "y", "x", 5), "x")
    2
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
    return error(f"deriv has no rule for {e}")
