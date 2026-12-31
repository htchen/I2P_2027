# Week 6 Practice - Problem 2 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p02_vectors_in_the_plane.py

"""
# Vectors in the Plane

A vector in the plane has two coordinates, `x` and `y`. Define a data type
for vectors: a constructor, two selectors, and three operations.

- `make_vect(x, y)` returns the vector with the coordinates `x` and `y`.
- `x_vect(v)` and `y_vect(v)` return the coordinates of the vector `v`.
- `add_vect(v, w)` returns the sum of two vectors: its coordinates are the
  sums of the coordinates.
- `sub_vect(v, w)` returns the difference `v` - `w`.
- `scale_vect(k, v)` returns the vector `v` with both coordinates multiplied
  by the number `k`.

The three operations must work above the abstraction barrier: they use
`make_vect`, `x_vect`, and `y_vect`, and they do not know how a vector is
stored. Some of the hidden tests replace your constructor and selectors by
functions that store a vector in another way, and then call your three
operations.

## Restrictions

- Respect the abstraction barrier: only `make_vect`, `x_vect`, and `y_vect`
  may use `pair`, `first`, or `rest`.
"""


from sicp import pair, first, rest


def make_vect(x, y):
    """Return the vector with the coordinates x and y.

    >>> v = make_vect(3, 4)
    >>> x_vect(v)
    3
    >>> y_vect(v)
    4
    """
    "*** YOUR CODE HERE ***"


def x_vect(v):
    """Return the x coordinate of the vector v."""
    "*** YOUR CODE HERE ***"


def y_vect(v):
    """Return the y coordinate of the vector v."""
    "*** YOUR CODE HERE ***"


def add_vect(v, w):
    """Return the sum of the vectors v and w.

    >>> s = add_vect(make_vect(1, 2), make_vect(10, 20))
    >>> x_vect(s)
    11
    >>> y_vect(s)
    22
    """
    "*** YOUR CODE HERE ***"


def sub_vect(v, w):
    """Return the difference v - w of the vectors v and w.

    >>> d = sub_vect(make_vect(1, 2), make_vect(10, 30))
    >>> x_vect(d)
    -9
    >>> y_vect(d)
    -28
    """
    "*** YOUR CODE HERE ***"


def scale_vect(k, v):
    """Return the vector v with both coordinates multiplied by the number k.

    >>> t = scale_vect(3, make_vect(1, -2))
    >>> x_vect(t)
    3
    >>> y_vect(t)
    -6
    """
    "*** YOUR CODE HERE ***"
