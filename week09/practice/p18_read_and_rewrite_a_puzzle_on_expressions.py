# Week 9 Practice - Problem 18 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p18_read_and_rewrite_a_puzzle_on_expressions.py

"""
# Read and Rewrite: A Puzzle on Expressions

An expression is a number, a variable, or a compound expression, as in
the lecture. The file below defines a function `puzzle` on expressions.
It is correct, but neither its name nor its docstring says what it
computes. It is also written for one representation only: it takes the
tuples apart with indexes and slices, and it puts new tuples together by
hand.

Read it first. Trace `puzzle(("+", ("+", "a", "b"), "c"))` by hand. Then
ask what the function does with other operators, and with expressions
that are nested more deeply, and say in two sentences what it computes.

Then write `puzzle_above(e)`. It returns the same expression as
`puzzle(e)` for every expression `e`, but it stays above the abstraction
barrier. It tells the kinds of expression apart with `is_number`,
`is_variable`, and `is_compound`, it takes a compound expression apart
with `operator` and `operands`, and it makes every compound expression
with `compound`. Your function has no index and no slice, and it does
not call `puzzle`.

Most of the hidden tests replace the six given functions by those of
another representation, in which a compound expression is not a tuple,
and they look at your result there. `operands` returns a tuple of
the operands in both representations.

The operators of the hidden tests are `+`, `*`, `-`, `/`, and `max`, and
every operation has one operand or more. The expressions are nested at
most 40 deep.

## Restrictions

- Do not use indexing or slicing.
- Do not use `puzzle`.
"""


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


def puzzle(e):
    """Return an expression that is computed from the expression e.

    >>> puzzle(("+", ("+", "a", "b"), "c"))
    ('+', 'a', 'b', 'c')
    >>> puzzle(("*", 2, ("+", "x", 1)))
    ('*', 2, ('+', 'x', 1))
    """
    if not isinstance(e, tuple):
        return e
    result = e[:1]
    rest = e[1:]
    while rest != ():
        first = puzzle(rest[0])
        rest = rest[1:]
        if e[0] in ("+", "*") and isinstance(first, tuple) and first[0] == e[0]:
            result = result + first[1:]
        else:
            result = result + (first,)
    return result


def puzzle_above(e):
    """Return the expression that puzzle(e) returns, and stay above the barrier.

    >>> puzzle_above(("+", ("+", "a", "b"), "c"))
    ('+', 'a', 'b', 'c')
    >>> puzzle_above(("*", 2, ("+", "x", 1)))
    ('*', 2, ('+', 'x', 1))
    """
    "*** YOUR CODE HERE ***"
