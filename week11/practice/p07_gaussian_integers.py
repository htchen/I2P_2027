# Week 11 Practice - Problem 7 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p07_gaussian_integers.py

"""
# Gaussian Integers

A Gaussian integer is a complex number `a + bi` whose two parts `a` and
`b` are integers. The number `i` has the square -1, so the product of two
Gaussian integers is

    (a + bi)(c + di) = (ac - bd) + (ad + bc)i

Write the class `Gaussian`.

- `Gaussian(re, im)` makes the number `re + im·i`. The attributes `re` and
  `im` hold its two parts.
- The display of a number is the expression that makes it, as in
  `Gaussian(3, -2)`.
- Two numbers are equal if both their parts are equal.
- `x + y`, `x - y`, and `x * y` are the sum, the difference, and the
  product. Each returns a new number, and `x` and `y` stay as they are.
- `x.conjugate()` returns a new number with the same `re` and the
  opposite `im`.
- `x.norm()` returns the integer `re² + im²`.

## Restrictions

- Do not import anything.
- Do not use `complex`.
"""


class Gaussian:
    """A complex number whose two parts are integers.

    >>> x = Gaussian(3, -2)
    >>> y = Gaussian(1, 4)
    >>> x
    Gaussian(3, -2)
    >>> x + y, x - y
    (Gaussian(4, 2), Gaussian(2, -6))
    >>> x * y
    Gaussian(11, 10)
    >>> Gaussian(0, 1) * Gaussian(0, 1) == Gaussian(-1, 0)
    True
    >>> x.conjugate(), x.norm()
    (Gaussian(3, 2), 13)
    >>> x * x.conjugate()
    Gaussian(13, 0)
    """

    def __init__(self, re, im):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def __eq__(self, other):
        "*** YOUR CODE HERE ***"

    def __add__(self, other):
        "*** YOUR CODE HERE ***"

    def __sub__(self, other):
        "*** YOUR CODE HERE ***"

    def __mul__(self, other):
        "*** YOUR CODE HERE ***"

    def conjugate(self):
        """Return the number with the same re and the opposite im."""
        "*** YOUR CODE HERE ***"

    def norm(self):
        """Return re squared plus im squared."""
        "*** YOUR CODE HERE ***"
