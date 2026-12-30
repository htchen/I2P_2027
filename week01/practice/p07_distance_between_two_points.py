# Week 1 Practice - Problem 7 - Standard (about 10 minutes)
# Check the examples:  python3 -m doctest p07_distance_between_two_points.py

"""
# Distance Between Two Points

Write a function `distance(x1, y1, x2, y2)` that returns the straight-line
distance between the points (x1, y1) and (x2, y2) in the plane. The distance
is the square root of the sum of the squared differences of the coordinates.

The coordinates may be any numbers. The result is a float. The function
`sqrt` is already imported for you.

## Restrictions

- Do not use `hypot`.
- Do not use `dist`.
"""


from math import sqrt


def distance(x1, y1, x2, y2):
    """Return the distance between the points (x1, y1) and (x2, y2).

    >>> distance(0, 0, 3, 4)
    5.0
    >>> distance(1, 1, 4, 5)
    5.0
    >>> distance(2, 7, 2, 7)
    0.0
    """
    "*** YOUR CODE HERE ***"
