# Week 9 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_formulas_as_people_write_them.py

"""
# Formulas as People Write Them

Section 9 of the lecture moved the operator into the middle,
`("x", "+", 3)`, and the programs above the barrier did not notice. But
every compound expression still had two operands and a tuple of its own:
`(("x", "*", "y"), "+", 3)`. People write less than that. They write
`x * y + 3` and trust the reader to know two rules.

- `*` and `/` are applied before `+` and `-`.
- Operators of the same rank are applied from left to right:
  `a - b - c` means `(a - b) - c`.

In this problem an expression is written as people write it. A compound
expression is a tuple in which operands and operators take turns, such as
`("x", "*", "y", "+", 3)`. It begins and ends with an operand, and it has
at least one operator. An operand is a number, a variable, or a tuple
again, which is read as an expression in parentheses:
`("x", "*", ("y", "+", 3))`. The operators are `"+"`, `"-"`, `"*"`, and
`"/"`.

Write the three functions below the barrier.

- `operator(e)` returns the operator of `e` that is applied last. In
  `("x", "*", "y", "+", 3)` that is `"+"`.
- `operands(e)` returns a tuple of two expressions: what stands in front
  of that operator, and what stands behind it. One item alone is the
  operand itself. Several items are an expression of their own, the tuple
  of these items. So the operands of `("x", "*", "y", "+", 3)` are
  `("x", "*", "y")` and `3`.
- `compound(op, a, b)` returns the expression that applies the operator
  `op` to the expressions `a` and `b`. An operand that is a number or a
  variable becomes one item of the result. An operand that is a tuple
  stays a tuple of its own only if the two rules need parentheses around
  it; otherwise its items go into the result one by one. So
  `compound("+", ("x", "*", "y"), 3)` is `("x", "*", "y", "+", 3)`, but
  `compound("*", ("x", "+", "y"), 3)` is `(("x", "+", "y"), "*", 3)`.

The three functions belong together: `operator` and `operands` must find
`op`, `a`, and `b` again in `compound(op, a, b)`.

Everything else is given, and it is the code of the lecture, word for
word. With your functions it reads and writes the formulas of people:

```text
evaluate(("x", "*", "y", "+", 3), env)           13, for x = 5 and y = 2
to_lisp(("x", "*", "y", "+", 3))                 '(+ (* x y) 3)'
deriv(("x", "*", "x", "+", 3, "*", "x"), "x")    ('x', '+', 'x', '+', 3)
```

`deriv` has rules for sums and products only, as in the lecture.

Plan before you write. Which operator of `a - b * c - d` is applied last,
and how can a program find it? When does an operand of a product need
parentheses, and when does the second operand of a difference?

In the hidden tests, the operands that `compound` is given have no
parentheses that the rules make unnecessary. A tuple has at most 100
operators, and tuples are nested at most 30 deep.
"""


from operator import add, sub, mul, truediv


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


def operator(e):
    """Return the operator of the compound expression e that is applied last.

    >>> operator(("x", "*", "y", "+", 3))
    '+'
    >>> operator(("a", "-", "b", "*", "c"))
    '-'
    >>> operator(("a", "*", ("b", "+", "c")))
    '*'
    """
    "*** YOUR CODE HERE ***"


def operands(e):
    """Return the tuple of the two operands of the operator of e.

    >>> operands(("x", "*", "y", "+", 3))
    (('x', '*', 'y'), 3)
    >>> operands(("a", "-", "b", "-", "c"))
    (('a', '-', 'b'), 'c')
    >>> operands(("a", "*", ("b", "+", "c")))
    ('a', ('b', '+', 'c'))
    """
    "*** YOUR CODE HERE ***"


def compound(op, a, b):
    """Return the expression that applies the operator op to a and b, with
    parentheses only where the rules need them.

    >>> compound("+", ("x", "*", "y"), 3)
    ('x', '*', 'y', '+', 3)
    >>> compound("*", ("x", "+", "y"), 3)
    (('x', '+', 'y'), '*', 3)
    >>> compound("-", "a", ("b", "-", "c"))
    ('a', '-', ('b', '-', 'c'))
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.


def lookup(key, table):
    """Return the value that the association list table gives for key.

    If no pair of the table has the key, return None.
    """
    for k, value in table:
        if k == key:
            return value
    return None


OPERATORS = [("+", add), ("-", sub), ("*", mul), ("/", truediv)]


def evaluate(e, env):
    """Return the value of the expression e.

    The association list env gives the values of the variables of e.

    >>> evaluate(("x", "*", "y", "+", 3), [("x", 5), ("y", 2)])
    13
    >>> evaluate((24, "/", 4, "/", 3), [])
    2.0
    """
    if is_number(e):
        return e
    if is_variable(e):
        return lookup(e, env)
    function = lookup(operator(e), OPERATORS)
    arguments = [evaluate(part, env) for part in operands(e)]
    return function(*arguments)


def to_lisp(e):
    """Return the expression e as a string in the notation of Lisp.

    >>> to_lisp(("x", "*", "y", "+", 3))
    '(+ (* x y) 3)'
    >>> to_lisp(("a", "-", "b", "-", "c"))
    '(- (- a b) c)'
    """
    if is_number(e) or is_variable(e):
        return str(e)
    parts = [operator(e)] + [to_lisp(part) for part in operands(e)]
    return "(" + " ".join(parts) + ")"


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


def deriv(e, var):
    """Return the derivative of the expression e with respect to the variable var.

    >>> deriv(("x", "*", "x", "+", 3, "*", "x"), "x")
    ('x', '+', 'x', '+', 3)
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
