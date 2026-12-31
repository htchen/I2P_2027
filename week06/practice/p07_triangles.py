# Week 6 Practice - Problem 7 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p07_triangles.py

"""
# Triangles

A triangle has three corners, and each corner is a point. Points are given
below, as in the lecture: `make_point`, `x_point`, `y_point`, and the
function `distance`. Define a data type for triangles on top of them.

- `make_triangle(a, b, c)` returns the triangle with the corner points `a`,
  `b`, and `c`.
- `corner_a(t)`, `corner_b(t)`, and `corner_c(t)` return the three corners
  of the triangle `t`, in the order in which they were given.
- `perimeter(t)` returns the sum of the lengths of the three sides.
- `area(t)` returns the area of the triangle. For the corners (x1, y1),
  (x2, y2), and (x3, y3), the area is half of the absolute value of
  `x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)`. Use this formula, and
  divide with `/`.

A pair has two parts and a triangle has three corners, so the constructor
needs more than one pair. `perimeter` and `area` must work above both
abstraction barriers: they use the functions for triangles and for points,
and they do not use `pair`, `first`, or `rest`. Some of the hidden tests
replace the constructors and selectors of both types by functions that
store the data in another way.

## Restrictions

- Respect the abstraction barrier: only `make_point`, `x_point`, `y_point`,
  `make_triangle`, `corner_a`, `corner_b`, and `corner_c` may use `pair`,
  `first`, or `rest`.
"""


from math import sqrt

from sicp import pair, first, rest


def make_point(x, y):
    """Return the point with the coordinates x and y."""
    return pair(x, y)


def x_point(p):
    """Return the x coordinate of the point p."""
    return first(p)


def y_point(p):
    """Return the y coordinate of the point p."""
    return rest(p)


def distance(p, q):
    """Return the distance between the points p and q."""
    dx = x_point(p) - x_point(q)
    dy = y_point(p) - y_point(q)
    return sqrt(dx * dx + dy * dy)


def make_triangle(a, b, c):
    """Return the triangle with the corner points a, b, and c.

    >>> t = make_triangle(make_point(0, 0), make_point(4, 0), make_point(4, 3))
    >>> x_point(corner_b(t))
    4
    >>> y_point(corner_c(t))
    3
    """
    "*** YOUR CODE HERE ***"


def corner_a(t):
    """Return the first corner of the triangle t."""
    "*** YOUR CODE HERE ***"


def corner_b(t):
    """Return the second corner of the triangle t."""
    "*** YOUR CODE HERE ***"


def corner_c(t):
    """Return the third corner of the triangle t."""
    "*** YOUR CODE HERE ***"


def perimeter(t):
    """Return the sum of the lengths of the three sides of the triangle t.

    >>> perimeter(make_triangle(make_point(0, 0), make_point(4, 0), make_point(4, 3)))
    12.0
    """
    "*** YOUR CODE HERE ***"


def area(t):
    """Return the area of the triangle t.

    >>> area(make_triangle(make_point(0, 0), make_point(4, 0), make_point(4, 3)))
    6.0
    >>> area(make_triangle(make_point(1, 1), make_point(2, 5), make_point(6, 2)))
    9.5
    """
    "*** YOUR CODE HERE ***"
