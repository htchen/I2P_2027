# Week 6 Practice - Problem 8 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p08_rectangles_in_two_representations.py

"""
# Rectangles in Two Representations

A rectangle in the plane has sides that are parallel to the axes. Points are
given below, as in the lecture: `make_point`, `x_point`, and `y_point`.
Define a data type for rectangles on top of them.

- `make_rect(p, q)` returns the rectangle of which the points `p` and `q`
  are two opposite corners. The corners may be given in any order: `p` may
  lie to the left or to the right of `q`, and above or below it.
- `rect_width(r)` returns the length of the horizontal sides of the
  rectangle `r`, and `rect_height(r)` returns the length of its vertical
  sides. Neither is negative.
- `perimeter(r)` returns the sum of the lengths of the four sides.
- `area(r)` returns the area of the rectangle.
- `is_square(r)` returns `True` if all four sides have the same length, and
  `False` otherwise.

`perimeter`, `area`, and `is_square` must work above the abstraction
barrier: they use `rect_width` and `rect_height` and do not know how a
rectangle is stored. The hidden tests check this with a second
representation. They replace your `make_rect`, `rect_width`, and
`rect_height` by functions that store a rectangle as one corner, a width,
and a height, and then call your three operations again.

## Restrictions

- Respect the abstraction barrier: only `make_point`, `x_point`, `y_point`,
  `make_rect`, `rect_width`, and `rect_height` may use `pair`, `first`, or
  `rest`.
"""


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


def make_rect(p, q):
    """Return the rectangle with the opposite corners p and q.

    >>> r = make_rect(make_point(1, 2), make_point(4, 6))
    >>> rect_width(r)
    3
    >>> rect_height(r)
    4
    """
    "*** YOUR CODE HERE ***"


def rect_width(r):
    """Return the length of the horizontal sides of the rectangle r.

    >>> rect_width(make_rect(make_point(4, 2), make_point(1, 6)))
    3
    """
    "*** YOUR CODE HERE ***"


def rect_height(r):
    """Return the length of the vertical sides of the rectangle r.

    >>> rect_height(make_rect(make_point(4, 6), make_point(1, 2)))
    4
    """
    "*** YOUR CODE HERE ***"


def perimeter(r):
    """Return the sum of the lengths of the four sides of the rectangle r.

    >>> perimeter(make_rect(make_point(1, 2), make_point(4, 6)))
    14
    """
    "*** YOUR CODE HERE ***"


def area(r):
    """Return the area of the rectangle r.

    >>> area(make_rect(make_point(1, 2), make_point(4, 6)))
    12
    """
    "*** YOUR CODE HERE ***"


def is_square(r):
    """Return True if all sides of the rectangle r have the same length.

    >>> is_square(make_rect(make_point(1, 2), make_point(4, 6)))
    False
    >>> is_square(make_rect(make_point(0, 0), make_point(5, -5)))
    True
    """
    "*** YOUR CODE HERE ***"
