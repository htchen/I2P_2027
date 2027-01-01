# Week 2 Practice - Problem 17 - Fundamental (about 10 minutes)
# Check the examples:  python3 -m doctest p17_mock_exam_problem_1_the_surface_of_a_box.py

"""
# Mock Exam, Problem 1: The Surface of a Box

A box has a width, a height, and a depth. Its surface is made of six
rectangles, two of each kind: width by height, width by depth, and height
by depth.

Define two functions.

- `rectangle_area(a, b)` returns the area of a rectangle with the sides `a`
  and `b`.
- `box_surface(width, height, depth)` returns the area of the whole surface
  of the box. It must call `rectangle_area`.

The arguments are non-negative numbers.

## Restrictions

- Your solution must use `rectangle_area`.
"""


def rectangle_area(a, b):
    """Return the area of a rectangle with the sides a and b.

    >>> rectangle_area(3, 4)
    12
    """
    "*** YOUR CODE HERE ***"


def box_surface(width, height, depth):
    """Return the area of the surface of a box.

    >>> box_surface(1, 2, 3)
    22
    >>> box_surface(2, 2, 2)
    24
    """
    "*** YOUR CODE HERE ***"
