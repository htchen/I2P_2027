# Week 15 Practice - Problem 7 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p07_cond_becomes_if.py

"""
# cond Becomes if

The small Lisp has one form for a choice, `if`. A case analysis with
several cases becomes a staircase of `if` forms. Scheme has a form of its
own for this, `cond`, which Week 2 showed beside Python's `elif`:

```text
(cond ((< x 0) (- 0 x))
      ((= x 0) 0)
      (else x))
```

Every clause is a test and an expression. The tests are evaluated in
order, and the value of the form is the value of the expression of the
first clause whose test is not false. The interpreter needs no new rule
of evaluation for this form, because it says the same as

```text
(if (< x 0) (- 0 x) (if (= x 0) 0 x))
```

Write `cond_to_if(e)`, which returns the expression `e` with every `cond`
form replaced by `if` forms. Expressions are nested tuples. A `cond` form
is `("cond", clause, ...)`, and each clause is a tuple
`(test, expression)`.

- A clause whose test is the symbol `else` is the last clause of its
  form. Its expression stands in the place where the last `if` has its
  `no` part.
- If a form has no `else` clause, the symbol `false` stands in that
  place. So the form `(cond)` without clauses becomes `false`.
- A `cond` form may stand anywhere: in a test, in the expression of a
  clause, as an operand, in the body of a `lambda`. All of them are
  replaced.
- One thing is left alone. A `quote` form, `("quote", x)`, is returned
  as it is, whatever `x` holds: that is data and not a program.

Plan before you write: what is the staircase for no clause, and how is
the staircase for some clauses made from the staircase for one clause
less?
"""


# Define your helper functions here.


def cond_to_if(e):
    """Return the expression e with every cond form replaced by if forms.

    >>> cond_to_if(("cond", (("<", "x", 0), ("-", 0, "x")), ("else", "x")))
    ('if', ('<', 'x', 0), ('-', 0, 'x'), 'x')
    >>> cond_to_if(("cond", (("=", "n", 1), 10), (("=", "n", 2), 20)))
    ('if', ('=', 'n', 1), 10, ('if', ('=', 'n', 2), 20, 'false'))
    >>> cond_to_if(("+", 1, ("cond", ("else", 5))))
    ('+', 1, 5)
    >>> cond_to_if(("quote", ("cond", ("else", 5))))
    ('quote', ('cond', ('else', 5)))
    """
    "*** YOUR CODE HERE ***"
