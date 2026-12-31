# Week 14 Practice - Problem 13 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p13_a_choice_in_the_calculator.py

"""
# A Choice in the Calculator

The lecture ended with something that no operator of the calculator can
do: leave one of its operands alone. This problem gives the calculator a
rule of evaluation for that.

The file gives you the operators of a calculator: the class `CalcError`,
the dictionary `OPERATORS`, and `calc_apply(op, args)`. There are `+` and
`*` for any number of operands, `-` and `/` for two operands, and the
comparisons `<`, `>`, `=`, which take two operands and give 1 for true
and 0 for false.

Write `eval_if(e)`, which returns the value of the expression `e`.
Expressions are the nested tuples of the lecture. The rules are those of
`calc_eval`, and one new rule, the fourth:

1. A number is its own value.
2. A symbol has no value: a `CalcError`.
3. The empty combination `()` has no value: a `CalcError`.
4. A combination whose first part is the symbol `if` is a *choice*:
   `("if", test, yes, no)`. If it does not have exactly three parts after
   the `if`, that is a mistake: a `CalcError` with the message
   `"if needs three parts"`, raised before any part is evaluated.
   Otherwise the value of `test` is computed first. If it is not 0, the
   value of the choice is the value of `yes`, and `no` is not evaluated.
   If it is 0, the value of the choice is the value of `no`, and `yes` is
   not evaluated.
5. For every other combination, the operands are evaluated from left to
   right, and then `calc_apply` is called with the operator and the list
   of their values.

The expressions inside an expression are evaluated by `eval_if` as well,
so a choice may stand anywhere: as an operand, as the test of another
choice, or as one of its branches. A part that is not evaluated is not
looked at: a mistake in it is not found.
"""


class CalcError(Exception):
    """A mistake of the person who uses the calculator. (Given.)"""


def product(numbers):
    """Return the product of a list of numbers. (Given.)"""
    result = 1
    for x in numbers:
        result = result * x
    return result


def binary(name, function):
    """Return an operator that takes exactly two numbers, in a list. (Given.)"""
    def operator_function(numbers):
        if len(numbers) != 2:
            raise CalcError(name + " needs two arguments")
        return function(numbers[0], numbers[1])
    return operator_function


OPERATORS = {
    "+": sum,
    "*": product,
    "-": binary("-", lambda a, b: a - b),
    "/": binary("/", lambda a, b: a / b),
    "<": binary("<", lambda a, b: 1 if a < b else 0),
    ">": binary(">", lambda a, b: 1 if a > b else 0),
    "=": binary("=", lambda a, b: 1 if a == b else 0),
}


def calc_apply(op, args):
    """Apply the operator op to the list of numbers args, and return the result.
    (Given.)"""
    if not isinstance(op, str) or op not in OPERATORS:
        raise CalcError("unknown operator: " + str(op))
    return OPERATORS[op](args)


def eval_if(e):
    """Return the value of the expression e, in which a choice may stand.

    >>> eval_if(("+", 1, ("*", 2, 3)))
    7
    >>> eval_if(("if", ("<", 2, 3), ("+", 1, 1), ("*", 5, 5)))
    2
    >>> eval_if(("if", 0, ("/", 1, 0), 5))
    5
    >>> eval_if(("+", 1, ("if", (">", 2, 3), 10, 20)))
    21
    """
    "*** YOUR CODE HERE ***"
