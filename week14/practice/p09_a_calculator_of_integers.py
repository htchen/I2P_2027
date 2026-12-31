# Week 14 Practice - Problem 9 - Standard (about 14 minutes)
# Check the examples:  python3 -m doctest p09_a_calculator_of_integers.py

"""
# A Calculator of Integers

An expression of this problem is an `int`, or a tuple `(op, left, right)`
of an operator and two operands. The operator is one of the strings
`"+"`, `"-"`, `"*"`, `"//"`, `"%"`, and it means what it means in Python.
The operands are expressions.

Define a class of exceptions `EvalError`, a subclass of `Exception`, for
the mistakes in an expression. Then write `int_eval(e)`, which returns
the value of the expression `e`, an integer.

If `e` is no expression, or if it has no value, `int_eval` raises an
`EvalError`. It looks for the mistakes in this order, and each mistake
has its message.

1. `e` is neither an `int` nor a tuple: `"not an expression"`.
2. `e` is a tuple, and its length is not 3: `"two operands needed"`.
3. The first item of the tuple is none of the five operators:
   `"unknown operator"`.
4. Now the two operands are evaluated, the left one first. A mistake in
   an operand is found here.
5. The operator is `//` or `%`, and the value of the right operand is 0:
   `"division by zero"`.

So no `ZeroDivisionError` leaves `int_eval`. For the person who uses the
calculator, a division by zero is one more mistake in the expression.

The tests do not use `True` or `False` as an expression.
"""


# Define the class EvalError here.


def int_eval(e):
    """Return the value of the expression e.

    >>> int_eval(("+", 1, ("*", 2, 3)))
    7
    >>> int_eval(("//", 17, ("%", 17, 5)))
    8
    >>> try:
    ...     print(int_eval(("//", 5, ("-", 2, 2))))
    ... except EvalError as problem:
    ...     print("EvalError:", problem)
    EvalError: division by zero
    >>> issubclass(EvalError, Exception)
    True
    """
    "*** YOUR CODE HERE ***"
