"""Week 11 example: a class whose instances behave like numbers.

Special methods let the objects of a class be displayed, compared, and
combined with the operators of the language. The rational numbers of Week
6 become values that are written as 1/2 + 1/3 is written in mathematics.

Run this file:    python3 rational_numbers.py

Before you run it: is 0.1 + 0.2 == 0.3 true in Python? And is
Rational(1, 10) + Rational(2, 10) == Rational(3, 10) true?
"""
from math import gcd


class Rational:
    """A rational number in lowest terms, with a positive denominator.

    >>> half, third = Rational(1, 2), Rational(1, 3)
    >>> half + third
    Rational(5, 6)
    >>> print(half - third, half * third, half / third)
    1/6 1/6 3/2
    >>> Rational(2, 4) == half, half < third, third < half
    (True, False, True)
    >>> Rational(3, -6)
    Rational(-1, 2)
    >>> print(Rational(6, 3))
    2
    """
    def __init__(self, numer, denom):
        if denom < 0:
            numer, denom = -numer, -denom
        g = gcd(numer, denom)
        self.numer = numer // g
        self.denom = denom // g
    def __repr__(self):
        return f"Rational({self.numer}, {self.denom})"
    def __str__(self):
        if self.denom == 1:
            return str(self.numer)
        return f"{self.numer}/{self.denom}"
    def __eq__(self, other):
        return self.numer == other.numer and self.denom == other.denom
    def __lt__(self, other):
        return self.numer * other.denom < other.numer * self.denom
    def __add__(self, other):
        return Rational(self.numer * other.denom + other.numer * self.denom,
                        self.denom * other.denom)
    def __sub__(self, other):
        return Rational(self.numer * other.denom - other.numer * self.denom,
                        self.denom * other.denom)
    def __mul__(self, other):
        return Rational(self.numer * other.numer, self.denom * other.denom)
    def __truediv__(self, other):
        return Rational(self.numer * other.denom, self.denom * other.numer)


def total(numbers):
    """Return the sum of a list of rational numbers.

    >>> total([Rational(1, 2), Rational(1, 3), Rational(1, 6)])
    Rational(1, 1)
    >>> total([])
    Rational(0, 1)
    """
    result = Rational(0, 1)
    for x in numbers:
        result = result + x
    return result


def harmonic(n):
    """Return 1 + 1/2 + 1/3 + ... + 1/n as an exact rational number.

    >>> harmonic(1), harmonic(2), harmonic(4)
    (Rational(1, 1), Rational(3, 2), Rational(25, 12))
    """
    return total([Rational(1, k) for k in range(1, n + 1)])


def power(x, n):
    """Return x multiplied by itself n times, for n >= 0.

    A variation: a function that was written for numbers works on the new
    class without a change, because it uses only the operator *.

    >>> power(2, 10)
    1024
    >>> power(Rational(2, 3), 3)
    Rational(8, 27)
    """
    result = x if n > 0 else 1
    for _ in range(n - 1):
        result = result * x
    return result


print("Arithmetic with the usual operators")
half, third = Rational(1, 2), Rational(1, 3)
print("  1/2 + 1/3 * 1/2 =", half + third * half, "  (the operators keep their order)")
print("  (1/2 + 1/3) * 1/2 =", (half + third) * half)
print("  half + third calls a method:", Rational.__add__(half, third))

print()
print("Two ways to show a value")
print("  print uses __str__:", half)
print("  a list uses __repr__:", [half, third, Rational(4, 2)])

print()
print("Exact and approximate")
print("  0.1 + 0.2 == 0.3:", 0.1 + 0.2 == 0.3, "  0.1 + 0.2 is", 0.1 + 0.2)
print("  Rational(1, 10) + Rational(2, 10) == Rational(3, 10):",
      Rational(1, 10) + Rational(2, 10) == Rational(3, 10))

print()
print("Functions of Python that rely on special methods")
numbers = [Rational(3, 4), Rational(1, 8), Rational(2, 3), Rational(1, 2)]
print("  sorted uses <:", sorted(numbers))
print("  max needs no other method:", max(numbers),
      "  in uses ==:", Rational(2, 4) in numbers)
print("  total:", total(numbers))

print()
print("Harmonic numbers, exactly")
for n in (1, 2, 3, 10, 20):
    h = harmonic(n)
    print(f"  harmonic({n:2d}) = {str(h):18s} about {h.numer / h.denom:.6f}")
print("  power(Rational(2, 3), 5):", power(Rational(2, 3), 5))
