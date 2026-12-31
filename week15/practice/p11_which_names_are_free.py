# Week 15 Practice - Problem 11 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p11_which_names_are_free.py

"""
# Which Names Are Free?

Under lexical scope the names in the body of a function are of two
kinds. A parameter gets its value from the call. Every other name is
*free* in the function: its value comes from the environment in which
the function was made. Which names are free can be read from the text of
a program, without running it, and that is why a program with lexical
scope can be understood by reading it.

Write `free_names(e)`, which returns the sorted list of the names that
occur free in the expression `e` of the small Lisp, each name once.
Expressions are nested tuples, and these are the rules.

- A number has no names.
- A symbol, which is a string, is a name, and it occurs free.
- `("quote", x)` has no names: `x` is data.
- `("lambda", parameters, body)` has the names that occur free in the
  body, without the parameters.
- `("if", test, yes, no)` has the names that occur free in one of its
  three parts. The word `if` is not a name.
- Every other tuple is a call. It has the names that occur free in one
  of its parts. The operator is a part like the others, so `+` and `car`
  are names. The empty tuple has no names.

A name can be a parameter in one place of an expression and free in
another: in `((lambda (x) x) x)` the last `x` occurs free.

Plan before you write: a helper function that returns a set makes the
rules short.
"""


# Define your helper functions here.


def free_names(e):
    """Return the sorted list of the names that occur free in the expression e.

    >>> free_names(("+", "x", ("*", "y", 2)))
    ['*', '+', 'x', 'y']
    >>> free_names(("lambda", ("x",), ("+", "x", "y")))
    ['+', 'y']
    >>> free_names(("lambda", ("n",), ("lambda", ("k",), ("+", "n", "k"))))
    ['+']
    >>> free_names((("lambda", ("x",), "x"), "x"))
    ['x']
    >>> free_names(("if", ("null?", "s"), ("quote", ("a", "b")), ("car", "s")))
    ['car', 'null?', 's']
    """
    "*** YOUR CODE HERE ***"
