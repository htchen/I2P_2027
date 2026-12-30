# Week 1 Practice - Problem 6 - Standard (about 10 minutes)
# Check the examples:  python3 -m doctest p06_area_of_a_ring.py

"""
# Area of a Ring

A ring is a disc of radius `outer` with a round hole of radius `inner` cut
from its centre. Define two functions.

- `circle_area(radius)` returns the area of a circle, pi times the radius
  squared.
- `ring_area(outer, inner)` returns the area of the ring. It must call
  `circle_area`.

The radii are non-negative numbers and `inner` is not larger than `outer`.
The name `pi` is already imported for you.

## Restrictions

- Your solution must use `circle_area`.
"""


from math import pi


def circle_area(radius):
    """Return the area of a circle with the given radius.

    >>> round(circle_area(1), 4)
    3.1416
    >>> round(circle_area(2), 4)
    12.5664
    """
    "*** YOUR CODE HERE ***"


def ring_area(outer, inner):
    """Return the area between two circles with the same centre.

    >>> round(ring_area(2, 1), 4)
    9.4248
    >>> ring_area(5, 5)
    0.0
    """
    "*** YOUR CODE HERE ***"
