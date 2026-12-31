# Week 16 Practice - Problem 7 - Standard (about 20 minutes)
# Check the examples:  python3 -m doctest p07_polynomials_as_values.py

"""
# Polynomials as Values

A polynomial is written down by its coefficients. The list `[3, 0, 2]`
stands for `3 + 0 * x + 2 * x ** 2`: item `k` is the coefficient of
`x ** k`. Write the class `Polynomial`.

- `Polynomial(coefficients)` takes a list of integers. Zeros at the end
  of the list say nothing: `[3, 0, 2, 0, 0]` stands for the same
  polynomial as `[3, 0, 2]`. The constructor keeps the **invariant** of
  the class: the attribute `coefficients` is a list whose last item is
  not 0. For the polynomial zero it is the empty list.
- The object has a list of its own. If the list that was given to the
  constructor is changed later, the polynomial stays as it is.
- The display is the expression that makes the polynomial from its
  attribute, as in `Polynomial([3, 0, 2])`.
- `p.degree()` returns the highest power whose coefficient is not 0,
  and -1 for the polynomial zero.
- `p.value(x)` returns the value of the polynomial for the number `x`.
- Two polynomials are equal if they have the same coefficients.
- `p + q` and `p * q` are the sum and the product. Each returns a new
  polynomial, and `p` and `q` stay as they are.

A polynomial is a value, as a picture is in the lecture: no method
changes one. The invariant is what makes the short test for equality
right, and every method may rely on it, because the constructor is the
only place where the attribute is set.

## Restrictions

- Do not import anything.
"""


class Polynomial:
    """A polynomial with integer coefficients.

    >>> p = Polynomial([1, 2])
    >>> q = Polynomial([1, -2, 0])
    >>> q
    Polynomial([1, -2])
    >>> p * q
    Polynomial([1, 0, -4])
    >>> p + q
    Polynomial([2])
    >>> (p * q).degree(), (p + q).degree()
    (2, 0)
    >>> Polynomial([3, 0, 2]).value(10)
    203
    >>> p + Polynomial([-1, -2]) == Polynomial([])
    True
    """

    def __init__(self, coefficients):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def degree(self):
        """Return the highest power whose coefficient is not 0, or -1."""
        "*** YOUR CODE HERE ***"

    def value(self, x):
        """Return the value of the polynomial for the number x."""
        "*** YOUR CODE HERE ***"

    def __eq__(self, other):
        "*** YOUR CODE HERE ***"

    def __add__(self, other):
        "*** YOUR CODE HERE ***"

    def __mul__(self, other):
        "*** YOUR CODE HERE ***"
