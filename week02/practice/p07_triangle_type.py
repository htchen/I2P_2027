# Week 2 Practice - Problem 7 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p07_triangle_type.py

"""
# Triangle Type

Three positive integers `a`, `b`, and `c` are the lengths of three sticks.
Write a function `triangle_type(a, b, c)` that returns one of four strings:

- `"not a triangle"` if the sticks cannot be the sides of a triangle. That
  is the case when one length is greater than or equal to the sum of the
  other two.
- `"equilateral"` if they form a triangle with three equal sides.
- `"isosceles"` if they form a triangle with exactly two equal sides.
- `"scalene"` if they form a triangle with three different sides.
"""


def triangle_type(a, b, c):
    """Return the type of the triangle with side lengths a, b, and c.

    >>> triangle_type(3, 3, 3)
    'equilateral'
    >>> triangle_type(5, 5, 8)
    'isosceles'
    >>> triangle_type(3, 4, 5)
    'scalene'
    >>> triangle_type(1, 1, 5)
    'not a triangle'
    """
    "*** YOUR CODE HERE ***"
