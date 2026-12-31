# Week 6 Practice - Problem 9 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p09_a_triple_made_of_functions.py

"""
# A Triple Made of Functions

The lecture made a pair out of a function. Do the same for a *triple*: one
value that holds three values. Nothing may be imported, and the triple must
be a function.

- `triple(a, b, c)` returns a function that stands for the triple of `a`,
  `b`, and `c`. How that function is called, and what it returns, is your
  decision.
- `first3(t)`, `second3(t)`, and `third3(t)` return the three parts of the
  triple `t`.
- `rotate(t)` returns a new triple with the parts of `t` moved one place to
  the left: the triple of `a`, `b`, and `c` becomes the triple of `b`, `c`,
  and `a`.
- `map3(f, t)` returns the triple of `f(a)`, `f(b)`, and `f(c)`, for a
  function `f` of one argument.

The parts may be any values, also functions or other triples. `rotate` and
`map3` must work above the abstraction barrier: they use `triple`, `first3`,
`second3`, and `third3`, and do not know how a triple is stored. Some of the
hidden tests replace those four functions by another representation, and
then call `rotate` and `map3`.

## Restrictions

- Do not import anything.
- Do not use indexing or slicing.
"""


def triple(a, b, c):
    """Return a function that stands for the triple of a, b, and c.

    >>> t = triple(10, 20, 30)
    >>> first3(t)
    10
    >>> second3(t)
    20
    >>> third3(t)
    30
    """
    "*** YOUR CODE HERE ***"


def first3(t):
    """Return the first part of the triple t."""
    "*** YOUR CODE HERE ***"


def second3(t):
    """Return the second part of the triple t."""
    "*** YOUR CODE HERE ***"


def third3(t):
    """Return the third part of the triple t."""
    "*** YOUR CODE HERE ***"


def rotate(t):
    """Return the triple of the second, the third, and the first part of t.

    >>> r = rotate(triple(10, 20, 30))
    >>> first3(r)
    20
    >>> third3(r)
    10
    """
    "*** YOUR CODE HERE ***"


def map3(f, t):
    """Return the triple of f applied to each part of the triple t.

    >>> m = map3(lambda x: x * x, triple(2, 3, 4))
    >>> second3(m)
    9
    """
    "*** YOUR CODE HERE ***"
