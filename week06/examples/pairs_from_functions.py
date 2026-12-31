"""Week 6 example: pairs made of functions.

This file imports nothing. Its pairs are functions: a pair is a function
that remembers the two parts in its parent frame. Rational numbers are built
on top, with the code of rational_numbers.py, and they work as before.

Run this file:    python3 pairs_from_functions.py

The file shows two representations of pairs by functions. Both keep the only
promise that pairs make: first(pair(a, b)) is a, and rest(pair(a, b)) is b.
"""


# ---------------------------------------------------------------------------
# Representation 1: a pair is a function that answers the requests 0 and 1.
# ---------------------------------------------------------------------------

def pair1(a, b):
    """Return a pair with the first part a and the rest b.

    >>> p = pair1(1, 2)
    >>> first1(p)
    1
    >>> rest1(p)
    2
    >>> rest1(first1(pair1(pair1(3, 4), 5)))
    4
    """
    def get(part):
        if part == 0:
            return a
        return b
    return get


def first1(p):
    """Return the first part of the pair p."""
    return p(0)


def rest1(p):
    """Return the rest of the pair p."""
    return p(1)


# ---------------------------------------------------------------------------
# Representation 2 (SICP, Exercise 2.4): a pair is a function that hands both
# parts to the function that it receives.
# ---------------------------------------------------------------------------

def pair2(a, b):
    """Return a pair with the first part a and the rest b.

    >>> first2(pair2(1, 2))
    1
    >>> rest2(pair2(1, 2))
    2
    >>> first2(rest2(pair2(1, pair2(2, 3))))
    2
    """
    return lambda m: m(a, b)


def first2(p):
    """Return the first part of the pair p."""
    return p(lambda a, b: a)


def rest2(p):
    """Return the rest of the pair p."""
    return p(lambda a, b: b)


# ---------------------------------------------------------------------------
# The barrier. The rest of the program uses the names pair, first, and rest.
# Which representation stands behind them is decided in this one line.
# ---------------------------------------------------------------------------

pair, first, rest = pair1, first1, rest1


# ---------------------------------------------------------------------------
# Rational numbers, exactly as in rational_numbers.py. Only make_rat, numer,
# and denom use pair, first, and rest.
# ---------------------------------------------------------------------------

def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b."""
    while b != 0:
        a, b = b, a % b
    return a


def make_rat(n, d):
    """Return the rational number n/d in lowest terms, with a positive denominator."""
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


def add_rat(x, y):
    """Return the sum of the rational numbers x and y.

    >>> s = add_rat(make_rat(1, 2), make_rat(1, 3))
    >>> numer(s)
    5
    >>> denom(s)
    6
    """
    return make_rat(numer(x) * denom(y) + numer(y) * denom(x),
                    denom(x) * denom(y))


def mul_rat(x, y):
    """Return the product of the rational numbers x and y.

    >>> numer(mul_rat(make_rat(2, 3), make_rat(3, 4)))
    1
    """
    return make_rat(numer(x) * numer(y), denom(x) * denom(y))


def show_rat(label, x):
    """Print a label and the rational number x on one line."""
    print(label, numer(x), "/", denom(x), sep="")


def demonstration():
    """Compute with pairs and with rational numbers, whatever pairs are made of."""
    p = pair(1, 2)
    q = pair(p, 3)
    print("  first(p) =", first(p), "   rest(p) =", rest(p))
    print("  first(first(q)) =", first(first(q)), "   rest(q) =", rest(q))
    half, third = make_rat(1, 2), make_rat(1, 3)
    show_rat("  1/2 + 1/3 = ", add_rat(half, third))
    show_rat("  1/2 * 1/3 = ", mul_rat(half, third))
    show_rat("  1/3 + 1/3 + 1/3 = ", add_rat(third, add_rat(third, third)))


print("Representation 1: a function that answers the requests 0 and 1")
demonstration()

# From here on the names pair, first, and rest stand for the functions of
# representation 2. The rational numbers do not notice.
pair, first, rest = pair2, first2, rest2

print()
print("Representation 2: a function that hands both parts to another function")
demonstration()

print()
print("What does such a pair look like? Start python3 -i pairs_from_functions.py")
print("and display pair1(1, 2). Python shows a function, something like")
print("  <function pair1.<locals>.get at 0x104e5c0e0>")
print("That is why the module sicp makes its pairs in another way: so that a")
print("pair is displayed as pair(1, 2).")
