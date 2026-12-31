# Week 14 Practice - Problem 16 - Challenging (about 35 minutes)
# Check the examples:  python3 -m doctest p16_a_calculator_without_recursion.py

"""
# A Calculator Without Recursion

`read_from` and `calc_eval` call themselves for every part of an
expression. So the calculator of the lecture cannot work with an
expression that is nested a few thousand deep: Python runs out of frames.
An interpreter for a real language must not have such a limit.

Write `deep_value(text)`, which returns the value of the expression that
the string `text` shows in the notation of Lisp, and which uses no
recursion. The expressions are those of the calculator with three
operators:

- `(+ a b ...)` is the sum of the operands, and `(+)` is 0;
- `(* a b ...)` is the product of the operands, and `(*)` is 1;
- `(- a b ...)` is the first operand minus all the others, and with one
  operand, `(- a)`, it is the negative of `a`. It has at least one
  operand.

The numbers are integers in a form that `int` accepts. Every text of the
tests is a correct expression, so the function needs no error messages.

The idea is the one of problems 7 and 11: keep what is not finished in a
list that is used as a stack. Here these are the combinations that have
been opened and not closed. A `(` begins a new combination on top of the
stack. An operator or a number belongs to the combination on top. A `)`
finishes the combination on top: take it from the stack, compute its
value, and give the value to the combination below, as its next operand.

The expressions of the tests are nested up to 20,000 deep and have up to
60,000 tokens. Go through the tokens with a `for` statement.
`tokens.pop(0)` moves all the tokens that are left, at every call, and
for a long text that takes far more time than all the rest of the work.

## Restrictions

- Do not use recursion; no function may call itself.
"""


# Define your helper functions here.


def deep_value(text):
    """Return the value of the expression that the string text shows.

    >>> deep_value("(+ 1 (* 2 3))")
    7
    >>> deep_value("(* (+ 1 2) (- 10 4) 2)")
    36
    >>> deep_value("(- 10 1 2 3)")
    4
    >>> deep_value("(+ 1 " * 3000 + "0" + ")" * 3000)
    3000
    """
    "*** YOUR CODE HERE ***"
