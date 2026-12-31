"""Week 6 example: pairs.

pair(a, b) glues two values into one value. first and rest give the two
parts back. A part of a pair may be a pair, so pairs can hold any number of
values.

Run this file:    python3 pairs.py
The file sicp.py must be in the same folder.

Before you read a line of the output, draw the boxes and pointers of the
pair on paper.
"""

from sicp import pair, first, rest, is_pair


def quotient_and_remainder(a, b):
    """Return the quotient and the remainder of a divided by b, as one pair.

    A function returns one value. A pair lets that value have two parts.

    >>> quotient_and_remainder(17, 5)
    pair(3, 2)
    >>> qr = quotient_and_remainder(100, 7)
    >>> first(qr) * 7 + rest(qr)
    100
    """
    return pair(a // b, a % b)


def smaller_and_larger(a, b):
    """Return the pair of the smaller and the larger of a and b.

    >>> smaller_and_larger(8, 3)
    pair(3, 8)
    >>> smaller_and_larger(3, 8)
    pair(3, 8)
    """
    if a <= b:
        return pair(a, b)
    return pair(b, a)


def make_triple(a, b, c):
    """Return one value that holds a, b, and c: a pair whose rest is a pair.

    >>> t = make_triple(1, 2, 3)
    >>> t
    pair(1, pair(2, 3))
    >>> triple_first(t)
    1
    """
    return pair(a, pair(b, c))


def triple_first(t):
    """Return the first value of a triple."""
    return first(t)


def triple_second(t):
    """Return the second value of a triple.

    >>> triple_second(make_triple("x", "y", "z"))
    'y'
    """
    return first(rest(t))


def triple_third(t):
    """Return the third value of a triple.

    >>> triple_third(make_triple("x", "y", "z"))
    'z'
    """
    return rest(rest(t))


def leftmost(x):
    """Return the value that is reached from x by taking first parts as long
    as the value is a pair.

    >>> leftmost(pair(pair(pair(1, 2), 3), 4))
    1
    >>> leftmost(7)
    7
    """
    while is_pair(x):
        x = first(x)
    return x


p = pair(1, 2)
q = pair(p, 3)
r = pair(q, pair(4, 5))

print("Pairs and their parts")
print("  p =", p)
print("  first(p) =", first(p), "   rest(p) =", rest(p))
print("  q =", q)
print("  first(q) =", first(q), "   first(first(q)) =", first(first(q)),
      "   rest(q) =", rest(q))
print("  r =", r)
print("  first(rest(r)) =", first(rest(r)),
      "   rest(first(first(r))) =", rest(first(first(r))))

print()
print("Is it a pair?")
print("  is_pair(p) =", is_pair(p), "   is_pair(first(p)) =", is_pair(first(p)))
print("  leftmost(r) =", leftmost(r), "   leftmost(42) =", leftmost(42))
print("  first(5) stops with the message:")
print("    TypeError: first needs a pair, but its argument is 5")

print()
print("Two results from one function")
qr = quotient_and_remainder(2027, 60)
print("  quotient_and_remainder(2027, 60) =", qr)
print("  2027 minutes are", first(qr), "hours and", rest(qr), "minutes")
print("  smaller_and_larger(8, 3) =", smaller_and_larger(8, 3))

print()
print("Three values in two pairs")
t = make_triple(2027, 9, 14)
print("  t =", t)
print("  its three values:", triple_first(t), triple_second(t), triple_third(t))
