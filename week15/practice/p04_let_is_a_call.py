# Week 15 Practice - Problem 4 - Fundamental (about 10 minutes)
# Check the examples:  python3 -m doctest p04_let_is_a_call.py

"""
# let Is a Call

Scheme has a form that gives names to values for the length of one
expression:

```text
(let ((x 3) (y 4))
  (+ (* x x) (* y y)))
```

The small Lisp needs no new rule of evaluation for this form, because it
says the same as a call of a `lambda` expression:

```text
((lambda (x y) (+ (* x x) (* y y))) 3 4)
```

The names become the parameters, the body of the `let` becomes the body
of the function, and the expressions for the values become the operands.
A form that is turned into other forms in this way is a derived
expression.

Write `let_to_call(e)`. Its argument is one `let` form as a nested tuple,
`("let", bindings, body)`, in which `bindings` is a tuple of pairs
`(name, expression)`. The function returns the call that says the same,
as a nested tuple.

The function evaluates nothing. It leaves the body and the expressions
of the bindings as they are, also where one of them is a `let` form
itself.
"""


def let_to_call(e):
    """Return the call of a lambda expression that says the same as the let form e.

    >>> body = ("+", ("*", "x", "x"), ("*", "y", "y"))
    >>> let_to_call(("let", (("x", 3), ("y", 4)), body))
    (('lambda', ('x', 'y'), ('+', ('*', 'x', 'x'), ('*', 'y', 'y'))), 3, 4)
    >>> let_to_call(("let", (("n", ("+", 1, 2)),), ("*", "n", "n")))
    (('lambda', ('n',), ('*', 'n', 'n')), ('+', 1, 2))
    >>> let_to_call(("let", (), 5))
    (('lambda', (), 5),)
    """
    "*** YOUR CODE HERE ***"
