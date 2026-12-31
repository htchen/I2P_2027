"""Week 6 example: interval arithmetic.

A measured quantity is known only within bounds: a resistor of "100 ohms,
5%" has a resistance between 95 and 105 ohms. An interval is a value with a
lower bound and an upper bound. This file computes with intervals, as SICP
does in section 2.1.4.

Run this file:    python3 interval_arithmetic.py
The file sicp.py must be in the same folder.

The last part of the output computes the resistance of two parallel
resistors with two formulas that are equal for numbers. Before you read it,
guess: are they equal for intervals?
"""

from sicp import pair, first, rest


# ---------------------------------------------------------------------------
# Below the barrier: an interval is a pair of its two bounds.
# ---------------------------------------------------------------------------

def make_interval(low, high):
    """Return the interval from low to high, for low <= high."""
    return pair(low, high)


def lower_bound(i):
    """Return the lower bound of the interval i."""
    return first(i)


def upper_bound(i):
    """Return the upper bound of the interval i."""
    return rest(i)


# ---------------------------------------------------------------------------
# Above the barrier: no pair, first, or rest from here on.
# ---------------------------------------------------------------------------

def print_interval(i):
    """Print the interval i in the form [low, high].

    >>> print_interval(make_interval(1, 2))
    [1, 2]
    """
    print("[", lower_bound(i), ", ", upper_bound(i), "]", sep="")


def add_interval(x, y):
    """Return the interval of all sums a + b, for a in x and b in y.

    >>> print_interval(add_interval(make_interval(1, 2), make_interval(3, 5)))
    [4, 7]
    """
    return make_interval(lower_bound(x) + lower_bound(y),
                         upper_bound(x) + upper_bound(y))


def sub_interval(x, y):
    """Return the interval of all differences a - b, for a in x and b in y.

    >>> print_interval(sub_interval(make_interval(5, 8), make_interval(1, 2)))
    [3, 7]
    >>> print_interval(sub_interval(make_interval(1, 2), make_interval(1, 2)))
    [-1, 1]
    """
    return make_interval(lower_bound(x) - upper_bound(y),
                         upper_bound(x) - lower_bound(y))


def mul_interval(x, y):
    """Return the interval of all products a * b, for a in x and b in y.

    >>> print_interval(mul_interval(make_interval(1, 2), make_interval(3, 5)))
    [3, 10]
    >>> print_interval(mul_interval(make_interval(-2, 3), make_interval(4, 5)))
    [-10, 15]
    """
    p1 = lower_bound(x) * lower_bound(y)
    p2 = lower_bound(x) * upper_bound(y)
    p3 = upper_bound(x) * lower_bound(y)
    p4 = upper_bound(x) * upper_bound(y)
    return make_interval(min(p1, p2, p3, p4), max(p1, p2, p3, p4))


def div_interval(x, y):
    """Return the interval of all quotients a / b, for a in x and b in y.

    The interval y must not contain 0.

    >>> print_interval(div_interval(make_interval(1, 2), make_interval(4, 5)))
    [0.2, 0.5]
    """
    assert lower_bound(y) > 0 or upper_bound(y) < 0, "the divisor contains 0"
    return mul_interval(x, make_interval(1 / upper_bound(y), 1 / lower_bound(y)))


def width(i):
    """Return half of the distance between the bounds of the interval i.

    >>> width(make_interval(95, 105))
    5.0
    """
    return (upper_bound(i) - lower_bound(i)) / 2


def center(i):
    """Return the number in the middle of the interval i.

    >>> center(make_interval(95, 105))
    100.0
    """
    return (lower_bound(i) + upper_bound(i)) / 2


def make_center_width(c, w):
    """Return the interval with the center c and the width w, for w >= 0.

    A variation: a second constructor. It is built on make_interval, so it
    stands above the barrier.

    >>> print_interval(make_center_width(100, 5))
    [95, 105]
    """
    return make_interval(c - w, c + w)


def make_center_percent(c, p):
    """Return the interval around c > 0 whose width is p percent of c.

    This is how the tolerance of a resistor is given (SICP, Exercise 2.12).

    >>> print_interval(make_center_percent(200, 10))
    [180.0, 220.0]
    """
    return make_center_width(c, c * p / 100)


def percent(i):
    """Return the width of the interval i as a percentage of its center.

    >>> percent(make_interval(180, 220))
    10.0
    """
    return 100 * width(i) / center(i)


def par1(r1, r2):
    """Return r1 * r2 / (r1 + r2): two resistors in parallel, first formula."""
    return div_interval(mul_interval(r1, r2), add_interval(r1, r2))


def par2(r1, r2):
    """Return 1 / (1 / r1 + 1 / r2): two resistors in parallel, second formula."""
    one = make_interval(1, 1)
    return div_interval(one, add_interval(div_interval(one, r1),
                                          div_interval(one, r2)))


def show_interval(label, i):
    """Print a label and the interval i on one line."""
    print(label, "[", lower_bound(i), ", ", upper_bound(i), "]", sep="")


x = make_interval(1, 2)
y = make_interval(3, 5)

print("Arithmetic with x = [1, 2] and y = [3, 5]")
show_interval("  x + y = ", add_interval(x, y))
show_interval("  y - x = ", sub_interval(y, x))
show_interval("  x * y = ", mul_interval(x, y))
show_interval("  x / y = ", div_interval(x, y))
show_interval("  [-2, 3] * [4, 5] = ",
              mul_interval(make_interval(-2, 3), make_interval(4, 5)))

print()
print("An interval minus itself is not [0, 0]")
show_interval("  x - x = ", sub_interval(x, x))
show_interval("  x / x = ", div_interval(x, x))

print()
print("Center and tolerance")
r = make_center_percent(100, 5)
show_interval("  100 ohms, 5%: ", r)
print("  center:", center(r), "   width:", width(r), "   percent:", percent(r))

print()
print("Two resistors between 2 and 4 ohms, in parallel")
r = make_interval(2, 4)
show_interval("  r * r / (r + r)     = ", par1(r, r))
show_interval("  1 / (1 / r + 1 / r) = ", par2(r, r))
print("  The true resistance lies between 1 and 2 ohms. In the first formula")
print("  every resistor appears twice, and each appearance is treated as a new,")
print("  independent measurement.")
