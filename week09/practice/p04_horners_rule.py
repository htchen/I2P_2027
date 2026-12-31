# Week 9 Practice - Problem 4 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p04_horners_rule.py

"""
# Horner's Rule

A polynomial such as 7 + 2x + 3x² is given by the list of its coefficients,
`[7, 2, 3]`: the constant comes first, and the coefficient of the highest
power comes last. Horner's rule writes a polynomial with as few
multiplications as possible:

```text
7 + 2x + 3x²   is   7 + x * (2 + x * 3)
```

In general, the polynomial with the coefficients a0, a1, a2, ... is
a0 + x * (a1 + x * (a2 + ...)).

Write `horner(coefficients, var)`, which returns this form as an
expression. `coefficients` is a list of at least one number, and `var` is
the variable, a symbol.

- For a single coefficient, the expression is the coefficient itself.
- For more coefficients, it is the sum of the first coefficient and a
  product: the variable times the Horner form of the other coefficients.

Build the sum and the product with the constructors `make_sum` and
`make_product` of the lecture, which are given, and give them their
arguments in the order of the sentence above. The constructors simplify,
so a coefficient 0 or 1 leaves no trace: `horner([0, 1], "x")` is `"x"`,
and not `("+", 0, ("*", "x", 1))`.

The lists of the hidden tests have at most 200 coefficients.

## Restrictions

- Your solution must use `make_sum`.
- Your solution must use `make_product`.
"""


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def compound(op, *args):
    """Return the compound expression with the operator op and the operands args."""
    return (op,) + args


def make_sum(a, b):
    """Return the sum of the expressions a and b, in a simple form."""
    if a == 0:
        return b
    if b == 0:
        return a
    if is_number(a) and is_number(b):
        return a + b
    return compound("+", a, b)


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


def horner(coefficients, var):
    """Return the polynomial with the given coefficients as an expression in
    the variable var, in the form of Horner's rule.

    >>> horner([7, 2, 3], "x")
    ('+', 7, ('*', 'x', ('+', 2, ('*', 'x', 3))))
    >>> horner([7, 2], "t")
    ('+', 7, ('*', 't', 2))
    >>> horner([7], "x")
    7
    >>> horner([0, 1], "x")
    'x'
    """
    "*** YOUR CODE HERE ***"
