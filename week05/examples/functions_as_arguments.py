"""Week 5 example: functions as arguments.

One pattern, "combine the terms for the indices 1 to n", is written once and
used for sums, products, and a numerical integral. The part that varies is
passed as a function.

Run this file:    python3 functions_as_arguments.py

Then change the term functions, or pass another combiner to accumulate, and
predict the result before you run the file again.
"""

from operator import add, mul


def identity(x):
    return x


def square(x):
    return x * x


def cube(x):
    return x * x * x


def summation(n, term):
    """Return term(1) + term(2) + ... + term(n).

    A loop, so that long sums are possible.

    >>> summation(4, identity)
    10
    >>> summation(4, square)
    30
    >>> summation(0, square)
    0
    """
    total, k = 0, 1
    while k <= n:
        total, k = total + term(k), k + 1
    return total


def product(n, term):
    """Return term(1) * term(2) * ... * term(n).

    >>> product(5, identity)
    120
    >>> product(0, identity)
    1
    """
    total, k = 1, 1
    while k <= n:
        total, k = total * term(k), k + 1
    return total


def accumulate(combiner, base, n, term):
    """Combine term(1), ..., term(n) with combiner, starting from base.

    >>> accumulate(add, 0, 4, square)
    30
    >>> accumulate(mul, 1, 5, identity)
    120
    >>> accumulate(max, 0, 9, lambda k: k * (10 - k))
    25
    """
    result, k = base, 1
    while k <= n:
        result, k = combiner(term(k), result), k + 1
    return result


def pi_term(k):
    """Return the k-th term of a sum that approaches pi."""
    return 8 / ((4 * k - 3) * (4 * k - 1))


def factorial(n):
    """Return n!.

    >>> factorial(5)
    120
    """
    return accumulate(mul, 1, n, identity)


def power(b, n):
    """Return b to the power n, for a non-negative integer n.

    >>> power(2, 10)
    1024
    """
    return accumulate(mul, 1, n, lambda k: b)


def integral(f, a, b, n):
    """Return an approximation of the integral of f from a to b.

    The interval is cut into n strips of the width dx. Each strip is
    replaced by a rectangle whose height is the value of f in the middle of
    the strip (the midpoint rule).

    >>> round(integral(cube, 0, 1, 100), 4)
    0.25
    >>> round(integral(identity, 0, 2, 10), 4)
    2.0
    """
    dx = (b - a) / n
    return dx * summation(n, lambda k: f(a + (k - 0.5) * dx))


print("One pattern, three sums")
print("  summation(10, identity) =", summation(10, identity))
print("  summation(10, square)   =", summation(10, square))
print("  summation(10, cube)     =", summation(10, cube))

print()
print("A term written on the spot, with lambda")
print("  the first 10 odd numbers add up to", summation(10, lambda k: 2 * k - 1))
print("  1 + 1/2 + ... + 1/10 =", summation(10, lambda k: 1 / k))

print()
print("A sum that approaches pi, slowly")
print("  100 terms:    ", summation(100, pi_term))
print("  10000 terms:  ", summation(10000, pi_term))
print("  1000000 terms:", summation(1000000, pi_term))

print()
print("accumulate: the combiner is a parameter too")
print("  factorial(10) =", factorial(10))
print("  power(3, 4)   =", power(3, 4))
print("  the largest k * (10 - k) is", accumulate(max, 0, 9, lambda k: k * (10 - k)))

print()
print("The integral of the cube from 0 to 1 is 1/4")
print("  with 10 strips:  ", integral(cube, 0, 1, 10))
print("  with 100 strips: ", integral(cube, 0, 1, 100))
print("  with 1000 strips:", integral(cube, 0, 1, 1000))
