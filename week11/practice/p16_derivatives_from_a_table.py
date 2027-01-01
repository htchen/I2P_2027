# Week 11 Practice - Problem 16 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p16_derivatives_from_a_table.py

"""
# Derivatives from a Table

The function `deriv` of Week 9 holds every rule of differentiation:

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
    if is_power(e):
        return make_product(
            make_product(exponent(e), make_power(base(e), exponent(e) - 1)),
            deriv(base(e), var))
    return error(f"deriv has no rule for {e}")
```

Whoever wants one more rule has to change this function. Take the rules
out of it and keep them in a table of operations. A compound expression
such as `("+", "x", 3)` is tagged data already: its operator is the tag,
and its operands are the contents. The functions `put` and `get` of the
lecture are given, and so are the functions on expressions and the three
constructors that simplify.

The table holds two operations, `"deriv"` and `"value"`, for every
operator. A function in the table is called a rule here. It takes two
arguments: the tuple of the operands of an expression, and the second
argument of the operation.

- `deriv(e, var)` returns the derivative of the expression `e` with respect
  to the variable `var`. It keeps the cases for a number and for a
  variable. For a compound expression it gets the rule
  `get("deriv", operator(e))` and returns what the rule returns for
  `operands(e)` and `var`.
- `value(e, env)` returns the value of the expression `e`. The dictionary
  `env` gives the value of every variable. The value of a number is the
  number. For a compound expression `value` gets the rule
  `get("value", operator(e))` and returns what it returns for
  `operands(e)` and `env`.
- `install_sums()` enters the two rules for the operator `"+"`,
  `install_products()` the two rules for `"*"`, and `install_powers()` the
  two rules for `"**"`. A sum and a product have two operands. A power has
  a base, which is an expression, and an exponent, which is a number.

Neither `deriv` nor `value` may name an operator. Each hidden test empties
the table and calls the three install functions. Some tests then enter
rules for an operator that you have not seen, or replace one of your
rules, and your `deriv` and `value` must follow the table.

The hidden tests do not look at the form of the result of `deriv`. They
compute its value for several values of `x` and `y`, so every expression
that is a correct derivative passes. The examples in the docstring of
`deriv` show what a solution returns that builds every expression with
the constructors.
"""


OPERATIONS = {}


def put(operation, tag, function):
    """Enter the function for an operation and a tag into the table."""
    OPERATIONS[(operation, tag)] = function


def get(operation, tag):
    """Return the function for an operation and a tag."""
    return OPERATIONS[(operation, tag)]


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def compound(op, *args):
    """Return the compound expression with the operator op and the operands args."""
    return (op,) + args


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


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


def make_power(u, n):
    """Return the expression u to the power of the number n, in a simple form."""
    if n == 0:
        return 1
    if n == 1:
        return u
    if is_number(u):
        return u ** n
    return compound("**", u, n)


def deriv(e, var):
    """Return the derivative of the expression e with respect to the variable var.

    >>> install_sums()
    >>> install_products()
    >>> install_powers()
    >>> deriv(("+", ("**", "x", 2), ("*", 4, "x")), "x")
    ('+', ('*', 2, 'x'), 4)
    >>> deriv(("*", "x", "y"), "x")
    'y'
    >>> deriv(("**", ("+", "x", "y"), 3), "z")
    0
    """
    "*** YOUR CODE HERE ***"


def value(e, env):
    """Return the value of the expression e. The dictionary env gives the
    values of its variables.

    >>> install_sums()
    >>> install_products()
    >>> install_powers()
    >>> value(("+", ("**", "x", 2), ("*", 4, "x")), {"x": 3})
    21
    >>> value(("*", "x", ("+", "y", 1)), {"x": 2, "y": 5})
    12
    """
    "*** YOUR CODE HERE ***"


def install_sums():
    """Enter the rules for the derivative and for the value of a sum.

    >>> install_sums()
    >>> get("deriv", "+")(("x", "y"), "x")
    1
    >>> get("value", "+")((3, 4), {})
    7
    """
    "*** YOUR CODE HERE ***"


def install_products():
    """Enter the rules for the derivative and for the value of a product.

    >>> install_products()
    >>> get("deriv", "*")(("x", "y"), "x")
    'y'
    >>> get("value", "*")((3, 4), {})
    12
    """
    "*** YOUR CODE HERE ***"


def install_powers():
    """Enter the rules for the derivative and for the value of a power.

    >>> install_powers()
    >>> get("deriv", "**")(("x", 3), "x")
    ('*', 3, ('**', 'x', 2))
    >>> get("value", "**")((2, 5), {})
    32
    """
    "*** YOUR CODE HERE ***"
