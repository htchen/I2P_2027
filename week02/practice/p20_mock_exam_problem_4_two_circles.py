# Week 2 Practice - Problem 20 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p20_mock_exam_problem_4_two_circles.py

"""
# Mock Exam, Problem 4: Two Circles

A circle is given by three integers: the coordinates `x` and `y` of its
centre, and its radius `r`, which is positive.

Write a function `common_points(x1, y1, r1, x2, y2, r2)` that returns the
number of points that lie on both circles.

If the two circles are the same circle, every point of one lies on the
other, and the function returns `-1`. For two different circles, let d be
the distance between the two centres:

- if d is equal to the sum of the radii, or to the difference of the radii,
  the circles touch: the result is 1;
- if d is smaller than the sum of the radii and larger than their
  difference, the circles cross: the result is 2;
- in every other case the circles have no common point: the result is 0.

The difference of the radii is the larger radius minus the smaller one.
The square of d is the sum of the squares of `x2 - x1` and `y2 - y1`.

The result must be exact for coordinates of any size. So use integer
arithmetic only: compare squares, and do not take a square root.

Plan before you write.

## Restrictions

- Do not use `sqrt`.
- Do not use `hypot`.
- Do not use `dist`.
"""


# Define your helper functions here.


def common_points(x1, y1, r1, x2, y2, r2):
    """Return how many points two circles have in common; -1 for the same circle.

    >>> common_points(0, 0, 5, 8, 0, 5)
    2
    >>> common_points(0, 0, 2, 4, 0, 2)
    1
    >>> common_points(0, 0, 1, 5, 0, 1)
    0
    >>> common_points(0, 0, 3, 0, 0, 3)
    -1
    """
    "*** YOUR CODE HERE ***"
