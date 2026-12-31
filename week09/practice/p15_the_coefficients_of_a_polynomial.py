# Week 9 Practice - Problem 15 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p15_the_coefficients_of_a_polynomial.py

"""
# The Coefficients of a Polynomial

The hour on differentiation left a question open: when are two formulas
the same? `make_sum` could not say. For polynomials in one variable there
is an answer. Multiply everything out and collect the powers of the
variable; two expressions are the same polynomial exactly if they have the
same coefficients.

Write `coefficients(e)`. The expression `e` is built from integers, one
variable, and four kinds of compound expression: sums `("+", a, b)`,
differences `("-", a, b)`, products `("*", a, b)`, and powers
`("**", a, n)`, where the exponent `n` is a non-negative integer and not an
expression. The function returns the list of the coefficients of the
polynomial that `e` stands for. The constant comes first and the
coefficient of the highest power last, so x² + 3x + 2 is `[2, 3, 1]`. The
last number of the list is not 0, with one exception: the list of the
polynomial 0 is `[0]`.

```text
(x + 1) * (x + 2)        [2, 3, 1]
(x + 1) ** 3             [1, 3, 3, 1]
x * x - x ** 2           [0]
```

Plan before you write. The coefficients of a sum come from the coefficients
of its two terms, and the coefficients of a product from those of its two
factors. A power is a product that is repeated. So the problem needs
functions that add and multiply lists of coefficients, and one that removes
zeros from the end of a list.

The functions of the lecture are given. Every variable in `e` has the same
name. In the hidden tests no polynomial has a degree above 40, and no
expression has more than 200 numbers and variables.

## Restrictions

- Your solution must be recursive.
- Do not import anything.
"""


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


def coefficients(e):
    """Return the list of the coefficients of the polynomial that the
    expression e stands for, the constant first.

    >>> coefficients(("*", ("+", "x", 1), ("+", "x", 2)))
    [2, 3, 1]
    >>> coefficients(("**", ("+", "x", 1), 3))
    [1, 3, 3, 1]
    >>> coefficients(("-", ("*", "x", "x"), ("**", "x", 2)))
    [0]
    >>> coefficients(7)
    [7]
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
