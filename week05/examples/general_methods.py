"""Week 5 example: functions as general methods.

fixed_point, average_damp, deriv, and newtons_method know nothing about the
problem that they solve. The problem is passed to them as a function.

Run this file:    python3 general_methods.py

The output compares two methods for the same equation, cos x = x, by the
number of steps that each one needs.
"""

from math import cos


def square(x):
    return x * x


def cube(x):
    return x * x * x


def fixed_point(f, guess, tolerance=0.00001):
    """Return a number x for which f(x) differs from x by less than tolerance.

    >>> round(fixed_point(cos, 1.0), 4)
    0.7391
    >>> round(fixed_point(lambda x: x / 2 + 1, 10.0), 3)
    2.0
    >>> round(fixed_point(cos, 1.0, tolerance=0.1), 1)
    0.7
    """
    next_guess = f(guess)
    while abs(next_guess - guess) >= tolerance:
        guess, next_guess = next_guess, f(next_guess)
    return next_guess


def fixed_point_steps(f, guess, tolerance=0.00001):
    """Return how many times fixed_point applies f for these arguments.

    >>> fixed_point_steps(cos, 1.0)
    29
    >>> fixed_point_steps(lambda x: x / 2 + 1, 10.0, 0.5)
    5
    """
    next_guess, steps = f(guess), 1
    while abs(next_guess - guess) >= tolerance:
        guess, next_guess, steps = next_guess, f(next_guess), steps + 1
    return steps


def average_damp(f):
    """Return the function that maps x to the average of x and f(x).

    >>> average_damp(square)(10)
    55.0
    """
    return lambda x: (x + f(x)) / 2


def sqrt(a):
    """Return an approximation of the square root of the positive number a.

    >>> round(sqrt(2), 6)
    1.414214
    >>> round(sqrt(9), 6)
    3.0
    """
    return fixed_point(average_damp(lambda y: a / y), 1.0)


def cube_root(a):
    """Return an approximation of the cube root of the positive number a.

    >>> round(cube_root(27), 3)
    3.0
    """
    return fixed_point(average_damp(lambda y: a / (y * y)), 1.0)


def deriv(g, dx=0.00001):
    """Return a function that approximates the derivative of g.

    >>> round(deriv(cube)(5), 3)
    75.0
    >>> round(deriv(square)(3), 3)
    6.0
    """
    return lambda x: (g(x + dx) - g(x)) / dx


def newton_transform(g):
    """Return the function whose fixed points are the zeros of g.

    >>> round(newton_transform(lambda y: y * y - 2)(1.0), 3)
    1.5
    """
    return lambda x: x - g(x) / deriv(g)(x)


def newtons_method(g, guess):
    """Return an approximate zero of g: a number x with g(x) close to 0.

    >>> round(newtons_method(lambda y: y * y - 2, 1.0), 6)
    1.414214
    >>> round(newtons_method(lambda x: x * x * x - 2 * x - 5, 2.0), 6)
    2.094551
    """
    return fixed_point(newton_transform(g), guess)


def nth_root(a, n):
    """Return an approximation of the n-th root of the positive number a.

    A variation: one more problem for Newton's method.

    >>> round(nth_root(32, 5), 6)
    2.0
    >>> round(nth_root(2, 2), 6)
    1.414214
    """
    return newtons_method(lambda y: y ** n - a, 1.0)


print("Fixed points by repeated application")
print("  of x / 2 + 1, from 10.0:", fixed_point(lambda x: x / 2 + 1, 10.0))
print("  of cos, from 1.0:       ", fixed_point(cos, 1.0))
print("  the golden ratio:       ", fixed_point(lambda x: 1 + 1 / x, 1.0))

print()
print("A default value and a keyword argument")
print("  fixed_point(cos, 1.0)                 =", fixed_point(cos, 1.0))
print("  fixed_point(cos, 1.0, tolerance=0.01) =",
      fixed_point(cos, 1.0, tolerance=0.01))

print()
print("Average damping makes the search for a square root converge")
print("  sqrt(2)       =", sqrt(2))
print("  sqrt(137)     =", sqrt(137))
print("  cube_root(27) =", cube_root(27))

print()
print("A derivative is a function made from a function")
print("  deriv(cube)(5)   =", deriv(cube)(5), "  (exactly 75)")
print("  deriv(square)(3) =", deriv(square)(3), "  (exactly 6)")

print()
print("Newton's method: the problem is one lambda expression")
print("  y * y = 2:        ", newtons_method(lambda y: y * y - 2, 1.0))
print("  x^3 - 2x - 5 = 0: ", newtons_method(lambda x: x * x * x - 2 * x - 5, 2.0))
print("  the 5th root of 32:", nth_root(32, 5))

print()
print("Two methods for cos x = x")
print("  repeated cosine: ", fixed_point(cos, 1.0),
      "after", fixed_point_steps(cos, 1.0), "steps")
print("  Newton's method: ", newtons_method(lambda x: cos(x) - x, 1.0),
      "after", fixed_point_steps(newton_transform(lambda x: cos(x) - x), 1.0), "steps")
