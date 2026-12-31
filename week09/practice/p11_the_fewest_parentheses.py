# Week 9 Practice - Problem 11 - Intermediate (about 18 minutes)
# Check the examples:  python3 -m doctest p11_the_fewest_parentheses.py

"""
# The Fewest Parentheses

`to_infix` of the lecture writes an expression in the usual notation, with
parentheses around every compound expression: `((x * y) + 3)`. People leave
out the parentheses that the rules of arithmetic make unnecessary, and
write `x * y + 3`.

Write `show(e)`, which returns the expression `e` as a string in the usual
notation with as few parentheses as possible. The operators are `"+"`,
`"-"`, `"*"`, and `"/"`, each with two operands. There is one space on each
side of an operator, as in `to_infix`, and a number or a variable is
written as `str` writes it. The numbers are not negative.

Python reads such a text by two rules, and your string must lead Python
back to the expression that you were given.

- `*` and `/` are applied before `+` and `-`: `a + b * c` means
  `a + (b * c)`.
- Operators of the same rank are applied from left to right:
  `a - b - c` means `(a - b) - c`, and `a / b * c` means `(a / b) * c`.

So `("-", ("-", "a", "b"), "c")` is written `a - b - c`, but
`("-", "a", ("-", "b", "c"))` needs its parentheses: `a - (b - c)`. The
same holds for `("+", "a", ("+", "b", "c"))`, which is `a + (b + c)`.
Without the parentheses Python would read another expression, although one
with the same value.

The functions of the lecture are given. The expressions of the hidden tests
have at most 300 numbers and variables, and their operations are nested at
most 100 deep.

## Restrictions

- Do not import anything.
- Do not use `eval`.
- Do not use `exec`.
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


def show(e):
    """Return the expression e in the usual notation, with as few
    parentheses as possible.

    >>> show(("+", ("*", "x", "y"), 3))
    'x * y + 3'
    >>> show(("*", ("+", "x", "y"), 3))
    '(x + y) * 3'
    >>> show(("-", ("-", "a", "b"), "c"))
    'a - b - c'
    >>> show(("-", "a", ("-", "b", "c")))
    'a - (b - c)'
    >>> show("x")
    'x'
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
