# Week 14 Practice - Problem 12 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p12_from_lisp_to_postfix.py

"""
# From Lisp to Postfix

A program that turns the programs of one language into programs of
another language is a *compiler*. Write a small one. Its source language
is the language of the calculator of the lecture, with expressions as
nested tuples. Its target is the postfix notation of problem 7, in which
every operator has exactly two operands and stands after them.

`to_postfix(e)` returns a string in postfix notation that has the value
of the expression `e`. The numbers of `e` are integers, the operators are
`+`, `-`, `*`, `/`, and an operator of the calculator takes any number of
operands. The table says what the function returns. In it, `A`, `B`, `C`
are the strings that `to_postfix` returns for the operands `a`, `b`, `c`.
The tokens of the result are separated by one space each.

| Expression | Result | Reason |
|---|---|---|
| a number `n` | `str(n)` | |
| `(+)` and `(*)` | `0` and `1` | the sum and the product of no numbers |
| `(+ a)` and `(* a)` | `A` | |
| `(+ a b c)` | `A B + C +` | from left to right, also for more operands |
| `(* a b c)` | `A B * C *` | the same |
| `(- a)` | `0 A -` | the negative of a |
| `(/ a)` | `1 A /` | 1 divided by a |
| `(- a b c)` | `A S -` | S is the result for `(+ b c)`: a minus the sum of the others |
| `(/ a b c)` | `A P /` | P is the result for `(* b c)`: a divided by their product |

The last two rows hold for any number of operands from two on. With two
operands, `(- a b)` gives `A B -`. In the tests, `-` and `/` have at
least one operand.
"""


def to_postfix(e):
    """Return a string in postfix notation that has the value of the expression e.

    >>> to_postfix(("+", 1, ("*", 2, 3)))
    '1 2 3 * +'
    >>> to_postfix(("*", ("+", 1, 2), ("-", 10, 4), 2))
    '1 2 + 10 4 - * 2 *'
    >>> to_postfix(("-", 10, 1, 2, 3))
    '10 1 2 + 3 + -'
    >>> to_postfix(("-", 5))
    '0 5 -'
    >>> to_postfix(("+",))
    '0'
    """
    "*** YOUR CODE HERE ***"
