# Week 9 Practice - Problem 7 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p07_differences_and_quotients.py

"""
# Differences and Quotients

The function `deriv` of the lecture differentiates sums and products:

```python
def deriv(e, var):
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
```

For a difference or a quotient it stops with an error, although the
evaluator knows `"-"` and `"/"`. Two more rules repair that:

```text
d(u - v)/dx = du/dx - dv/dx
d(u / v)/dx = (du/dx * v - u * dv/dx) / (v * v)
```

The functions for sums and products are given below. So are the predicates
and the selectors of the two new kinds of expression: `is_difference`,
`minuend`, and `subtrahend` for `("-", u, v)`, and `is_quotient`,
`dividend`, and `divisor` for `("/", u, v)`. Write the rest.

- `make_difference(a, b)` returns the difference of the expressions `a` and
  `b` in a simple form. If `b` is 0, it is `a`. If both are numbers, it is
  the number `a - b`. In every other case it is the compound expression
  `("-", a, b)`.
- `make_quotient(a, b)` returns the quotient of the expressions `a` and `b`
  in a simple form. If `a` is 0, it is 0. If `b` is 1, it is `a`. In every
  other case it is the compound expression `("/", a, b)`; two numbers are
  not divided.
- `deriv(e, var)` is the function above with the two new rules.

The hidden tests compare the results of the two constructors with the
expressions that are described here. For `deriv` they do not look at the
form of the result. They compute its value for several values of `x` and
`y`, so every expression that is a correct derivative passes. The examples
in the docstring of `deriv` show what a solution returns that builds every
expression with the constructors.

## Restrictions

- Your solution must be recursive.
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
    """Return the second term of the sum e."""
    return operands(e)[1]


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
    """Return the second factor of the product e."""
    return operands(e)[1]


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


def is_difference(e):
    """Return True if the expression e is a difference."""
    return is_compound(e) and operator(e) == "-"


def minuend(e):
    """Return the expression from which the difference e subtracts."""
    return operands(e)[0]


def subtrahend(e):
    """Return the expression that the difference e subtracts."""
    return operands(e)[1]


def is_quotient(e):
    """Return True if the expression e is a quotient."""
    return is_compound(e) and operator(e) == "/"


def dividend(e):
    """Return the expression that the quotient e divides."""
    return operands(e)[0]


def divisor(e):
    """Return the expression by which the quotient e divides."""
    return operands(e)[1]


def make_difference(a, b):
    """Return the difference of the expressions a and b, in a simple form.

    >>> make_difference("x", 0)
    'x'
    >>> make_difference(7, 2)
    5
    >>> make_difference("x", "y")
    ('-', 'x', 'y')
    """
    "*** YOUR CODE HERE ***"


def make_quotient(a, b):
    """Return the quotient of the expressions a and b, in a simple form.

    >>> make_quotient(0, "x")
    0
    >>> make_quotient("x", 1)
    'x'
    >>> make_quotient(6, 3)
    ('/', 6, 3)
    """
    "*** YOUR CODE HERE ***"


def deriv(e, var):
    """Return the derivative of the expression e with respect to the variable var.

    >>> deriv(("-", ("*", 5, "x"), "y"), "x")
    5
    >>> deriv(("-", "x", "y"), "z")
    0
    >>> deriv(("/", "x", 4), "y")
    0
    """
    "*** YOUR CODE HERE ***"
