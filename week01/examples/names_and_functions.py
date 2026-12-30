"""Week 1 example: names, def statements, and functions built from functions.

These are the first three functions of SICP (section 1.1.4), in Python.

Run the demonstration:      python3 names_and_functions.py
Run the docstring examples: python3 -m doctest -v names_and_functions.py
"""

from math import pi
from operator import add, mul


def square(x):
    """Return x times x.

    >>> square(21)
    441
    >>> square(square(3))
    81
    """
    return mul(x, x)


def sum_squares(x, y):
    """Return the sum of the squares of x and y.

    >>> sum_squares(3, 4)
    25
    """
    return add(square(x), square(y))


def f(a):
    """Return the sum of the squares of a + 1 and a * 2.

    >>> f(5)
    136
    """
    return sum_squares(add(a, 1), mul(a, 2))


def cube(x):
    """Return x times x times x.

    >>> cube(3)
    27
    """
    return mul(x, square(x))


def average(x, y):
    """Return the number halfway between x and y.

    >>> average(3, 4)
    3.5
    """
    return (x + y) / 2


print("Names bound by assignment")
radius = 10
print("  radius            =", radius)
print("  2 * radius        =", 2 * radius)
print("  pi * radius ** 2  =", pi * radius ** 2)

print()
print("A name is bound to a value, not to an expression")
x = 2
y = x + 1
x = 10
print("  after x = 2, y = x + 1, x = 10:  y =", y)

print()
print("Functions are values and can be given new names")
largest = max
print("  largest = max; largest(3, 8) =", largest(3, 8))

print()
print("Functions defined with def")
print("  square(21)         =", square(21))
print("  square(square(3))  =", square(square(3)))
print("  sum_squares(3, 4)  =", sum_squares(3, 4))
print("  f(5)               =", f(5))
print("  cube(3)            =", cube(3))
print("  average(3, 4)      =", average(3, 4))
