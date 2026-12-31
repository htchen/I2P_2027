"""Week 6 example: data made of data.

A point is made of two numbers. A segment is made of two points. Each type
has a constructor and selectors, and each layer of the program uses only the
layer directly below it.

Run this file:    python3 points_and_segments.py
The file sicp.py must be in the same folder.

Read midpoint and segment_length: neither of them says how a point or a
segment is stored.
"""

from math import sqrt

from sicp import pair, first, rest


# ---------------------------------------------------------------------------
# Points: a point is a pair of two coordinates.
# ---------------------------------------------------------------------------

def make_point(x, y):
    """Return the point with the coordinates x and y."""
    return pair(x, y)


def x_point(p):
    """Return the x coordinate of the point p."""
    return first(p)


def y_point(p):
    """Return the y coordinate of the point p."""
    return rest(p)


# Above the barrier of points.

def print_point(p):
    """Print the point p in the form (x, y).

    >>> print_point(make_point(3, -4))
    (3, -4)
    """
    print("(", x_point(p), ", ", y_point(p), ")", sep="")


def distance(p, q):
    """Return the distance between the points p and q.

    >>> distance(make_point(0, 0), make_point(3, 4))
    5.0
    >>> distance(make_point(1, 2), make_point(1, 2))
    0.0
    """
    dx = x_point(p) - x_point(q)
    dy = y_point(p) - y_point(q)
    return sqrt(dx * dx + dy * dy)


def translate(p, dx, dy):
    """Return the point that lies dx to the right of p and dy above it.

    >>> print_point(translate(make_point(1, 2), 10, 20))
    (11, 22)
    """
    return make_point(x_point(p) + dx, y_point(p) + dy)


# ---------------------------------------------------------------------------
# Segments: a segment is a pair of two points.
# ---------------------------------------------------------------------------

def make_segment(start, end):
    """Return the line segment from the point start to the point end."""
    return pair(start, end)


def start_segment(s):
    """Return the point at which the segment s starts."""
    return first(s)


def end_segment(s):
    """Return the point at which the segment s ends."""
    return rest(s)


# Above the barrier of segments: no pair, first, or rest from here on.

def midpoint(s):
    """Return the point in the middle of the segment s.

    >>> print_point(midpoint(make_segment(make_point(1, 2), make_point(5, 8))))
    (3.0, 5.0)
    """
    a, b = start_segment(s), end_segment(s)
    return make_point((x_point(a) + x_point(b)) / 2,
                      (y_point(a) + y_point(b)) / 2)


def segment_length(s):
    """Return the length of the segment s.

    >>> segment_length(make_segment(make_point(1, 2), make_point(4, 6)))
    5.0
    """
    return distance(start_segment(s), end_segment(s))


def translate_segment(s, dx, dy):
    """Return the segment s moved by dx to the right and dy upwards.

    A variation: an operation on segments that is built from the operation
    on points with the same name.

    >>> diagonal = make_segment(make_point(0, 0), make_point(3, 4))
    >>> moved = translate_segment(diagonal, 1, 1)
    >>> print_point(start_segment(moved))
    (1, 1)
    >>> print_point(end_segment(moved))
    (4, 5)
    >>> segment_length(moved)
    5.0
    """
    return make_segment(translate(start_segment(s), dx, dy),
                        translate(end_segment(s), dx, dy))


def reverse_segment(s):
    """Return the segment that runs from the end of s to its start.

    >>> s = make_segment(make_point(1, 2), make_point(5, 8))
    >>> print_point(start_segment(reverse_segment(s)))
    (5, 8)
    """
    return make_segment(end_segment(s), start_segment(s))


def is_horizontal(s):
    """Return True if both ends of the segment s have the same y coordinate.

    >>> is_horizontal(make_segment(make_point(1, 2), make_point(9, 2)))
    True
    >>> is_horizontal(make_segment(make_point(1, 2), make_point(1, 9)))
    False
    """
    return y_point(start_segment(s)) == y_point(end_segment(s))


def show_point(label, p):
    """Print a label and the point p on one line."""
    print(label, "(", x_point(p), ", ", y_point(p), ")", sep="")


a = make_point(1, 2)
b = make_point(5, 8)
s = make_segment(a, b)

print("A segment and its parts")
print("  the stored value:", s)
show_point("  it starts at ", start_segment(s))
show_point("  it ends at   ", end_segment(s))
show_point("  its midpoint is ", midpoint(s))
print("  its length is", segment_length(s))
print("  is it horizontal?", is_horizontal(s))

print()
print("New points and segments from old ones")
show_point("  a moved by (10, 20): ", translate(a, 10, 20))
moved = translate_segment(s, -1, -2)
show_point("  s moved by (-1, -2) starts at ", start_segment(moved))
show_point("  and ends at ", end_segment(moved))
print("  its length is still", segment_length(moved))
show_point("  the reversed segment starts at ", start_segment(reverse_segment(s)))

print()
print("Python cannot tell a point from any other pair of numbers:")
print("  distance(pair(0, 0), pair(3, 4)) =", distance(pair(0, 0), pair(3, 4)))
print("  The types exist in the names of the functions, and in your head.")
