"""Week 6 example: exact arithmetic with rational numbers.

A rational number is one value with two parts. make_rat builds it, numer and
denom give the parts back, and every other function of this file uses those
three and nothing below them.

Run this file:    python3 rational_numbers.py
The file sicp.py must be in the same folder.

An experiment: replace the body of make_rat by the single line
"return pair(n, d)" and run the file again. Which lines of the output
change? How many functions did you have to change for that?
"""

from sicp import pair, first, rest


def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b.

    >>> gcd(12, 18)
    6
    >>> gcd(7, 0)
    7
    """
    while b != 0:
        a, b = b, a % b
    return a


# ---------------------------------------------------------------------------
# Below the barrier: only these three functions know that a rational number
# is a pair.
# ---------------------------------------------------------------------------

def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0.

    The numerator and the denominator of the result have no common factor,
    and the denominator is positive.

    >>> print_rat(make_rat(6, 9))
    2/3
    >>> print_rat(make_rat(1, -2))
    -1/2
    >>> print_rat(make_rat(0, -5))
    0/1
    """
    assert d != 0, "the denominator of a rational number cannot be 0"
    g = gcd(abs(n), abs(d))
    if d < 0:
        g = -g
    return pair(n // g, d // g)


def numer(x):
    """Return the numerator of the rational number x."""
    return first(x)


def denom(x):
    """Return the denominator of the rational number x."""
    return rest(x)


# ---------------------------------------------------------------------------
# Above the barrier: no pair, first, or rest from here on.
# ---------------------------------------------------------------------------

def add_rat(x, y):
    """Return the sum of the rational numbers x and y.

    >>> print_rat(add_rat(make_rat(1, 2), make_rat(1, 3)))
    5/6
    >>> print_rat(add_rat(make_rat(1, 3), make_rat(1, 3)))
    2/3
    """
    return make_rat(numer(x) * denom(y) + numer(y) * denom(x),
                    denom(x) * denom(y))


def sub_rat(x, y):
    """Return the difference x - y of the rational numbers x and y.

    >>> print_rat(sub_rat(make_rat(1, 3), make_rat(1, 2)))
    -1/6
    """
    return make_rat(numer(x) * denom(y) - numer(y) * denom(x),
                    denom(x) * denom(y))


def mul_rat(x, y):
    """Return the product of the rational numbers x and y.

    >>> print_rat(mul_rat(make_rat(2, 3), make_rat(3, 4)))
    1/2
    """
    return make_rat(numer(x) * numer(y), denom(x) * denom(y))


def div_rat(x, y):
    """Return the quotient x / y of the rational numbers x and y.

    >>> print_rat(div_rat(make_rat(1, 2), make_rat(-1, 3)))
    -3/2
    """
    return make_rat(numer(x) * denom(y), denom(x) * numer(y))


def equal_rat(x, y):
    """Return True if the rational numbers x and y are equal.

    >>> equal_rat(make_rat(2, 4), make_rat(1, 2))
    True
    >>> equal_rat(make_rat(1, 2), make_rat(1, 3))
    False
    """
    return numer(x) * denom(y) == numer(y) * denom(x)


def less_rat(x, y):
    """Return True if the rational number x is smaller than y.

    The comparison relies on a promise of make_rat: denominators are
    positive.

    >>> less_rat(make_rat(1, 3), make_rat(1, 2))
    True
    >>> less_rat(make_rat(1, -2), make_rat(1, 3))
    True
    >>> less_rat(make_rat(2, 4), make_rat(1, 2))
    False
    """
    return numer(x) * denom(y) < numer(y) * denom(x)


def rat_to_float(x):
    """Return the float nearest to the rational number x.

    >>> rat_to_float(make_rat(3, 4))
    0.75
    """
    return numer(x) / denom(x)


def print_rat(x):
    """Print the rational number x in the form numerator/denominator."""
    print(numer(x), "/", denom(x), sep="")


def harmonic(n):
    """Return 1 + 1/2 + 1/3 + ... + 1/n as a rational number, for n >= 1.

    A variation: a loop that adds rational numbers as an earlier loop added
    integers.

    >>> print_rat(harmonic(1))
    1/1
    >>> print_rat(harmonic(4))
    25/12
    >>> print_rat(harmonic(10))
    7381/2520
    """
    total, k = make_rat(0, 1), 1
    while k <= n:
        total, k = add_rat(total, make_rat(1, k)), k + 1
    return total


def show_rat(label, x):
    """Print a label and the rational number x on one line."""
    print(label, numer(x), "/", denom(x), sep="")


half = make_rat(1, 2)
third = make_rat(1, 3)

print("Arithmetic with 1/2 and 1/3")
show_rat("  sum:        ", add_rat(half, third))
show_rat("  difference: ", sub_rat(half, third))
show_rat("  product:    ", mul_rat(half, third))
show_rat("  quotient:   ", div_rat(half, third))

print()
print("The constructor keeps its promises")
show_rat("  make_rat(6, 9) is    ", make_rat(6, 9))
show_rat("  make_rat(1, -2) is   ", make_rat(1, -2))
show_rat("  make_rat(-6, -9) is  ", make_rat(-6, -9))
show_rat("  1/3 + 1/3 is         ", add_rat(third, third))
show_rat("  1/2 + 1/3 + 1/6 is   ", add_rat(add_rat(half, third), make_rat(1, 6)))

print()
print("Floats are approximate, rational numbers are exact")
print("  0.1 + 0.2 == 0.3 is", 0.1 + 0.2 == 0.3)
print("  1/10 + 2/10 equals 3/10:",
      equal_rat(add_rat(make_rat(1, 10), make_rat(2, 10)), make_rat(3, 10)))
print("  1/2 + 1/3 as floats:", 1 / 2 + 1 / 3, "   5/6 as a float:", 5 / 6)

print()
print("Harmonic numbers, exactly")
n = 1
while n <= 8:
    h = harmonic(n)
    print("  harmonic(", n, ") = ", numer(h), "/", denom(h), sep="")
    n = n + 1
show_rat("  harmonic(30) = ", harmonic(30))
print("  harmonic(30) as a float:", rat_to_float(harmonic(30)))
