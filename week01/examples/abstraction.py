"""Week 1 example: building a program in layers of small functions.

ring_area is written with circle_area, which is written with square.
distance is written with hypotenuse. Each function does one job and can be
understood and tested on its own.

Run the demonstration:      python3 abstraction.py
Run the docstring examples: python3 -m doctest -v abstraction.py
"""

from math import pi, sqrt


def square(x):
    """Return x times x.

    >>> square(5)
    25
    """
    return x * x


def circle_area(radius):
    """Return the area of a circle with the given radius.

    >>> round(circle_area(1), 4)
    3.1416
    """
    return pi * square(radius)


def ring_area(outer, inner):
    """Return the area between two circles with the same centre.

    >>> round(ring_area(2, 1), 4)
    9.4248
    >>> ring_area(3, 3)
    0.0
    """
    return circle_area(outer) - circle_area(inner)


def hypotenuse(a, b):
    """Return the longest side of a right triangle with shorter sides a and b.

    >>> hypotenuse(3, 4)
    5.0
    """
    return sqrt(square(a) + square(b))


def distance(x1, y1, x2, y2):
    """Return the distance between the points (x1, y1) and (x2, y2).

    >>> distance(1, 1, 4, 5)
    5.0
    """
    return hypotenuse(x2 - x1, y2 - y1)


def distance_with_local_names(x1, y1, x2, y2):
    """Return the same distance, naming the intermediate results.

    >>> distance_with_local_names(1, 1, 4, 5)
    5.0
    """
    dx = x2 - x1
    dy = y2 - y1
    return sqrt(square(dx) + square(dy))


print("Layers of functions")
print("  square(5)          =", square(5))
print("  circle_area(1)     =", circle_area(1))
print("  ring_area(2, 1)    =", ring_area(2, 1))
print("  hypotenuse(3, 4)   =", hypotenuse(3, 4))
print("  distance(1, 1, 4, 5)                   =", distance(1, 1, 4, 5))
print("  distance_with_local_names(1, 1, 4, 5)  =",
      distance_with_local_names(1, 1, 4, 5))

print()
print("The same ring area without helper functions: correct, but harder to read")
outer = 2
inner = 1
print("  pi * outer * outer - pi * inner * inner  =",
      pi * outer * outer - pi * inner * inner)
