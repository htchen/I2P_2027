# Week 11 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_money_that_displays_itself.py

"""
# Money That Displays Itself

Write the class `Money` for amounts of money in dollars and cents.

- `Money(dollars, cents)` makes an amount. Both numbers are whole numbers
  that are not negative. An object keeps its amount in two attributes:
  `dollars`, and `cents`, which is always between 0 and 99. So
  `Money(1, 250)` has `dollars` 3 and `cents` 50.
- The display of an amount is the expression that makes it, with the
  cents between 0 and 99: `Money(1, 250)` is displayed as `Money(3, 50)`.
- `print` shows an amount as a price: a dollar sign, the dollars, a point,
  and the cents with two digits, as in `$3.50` and `$12.05`.
- Two amounts are equal if they are the same amount of money.
- `a.plus(b)` returns a new amount, the sum of the amounts `a` and `b`.
  The amounts `a` and `b` stay as they are.
"""


class Money:
    """An amount of money in dollars and cents.

    >>> price = Money(1, 250)
    >>> price
    Money(3, 50)
    >>> price.dollars, price.cents
    (3, 50)
    >>> print(price)
    $3.50
    >>> print(Money(12, 5))
    $12.05
    >>> Money(0, 100) == Money(1, 0)
    True
    >>> Money(1, 0) == Money(1, 1)
    False
    >>> Money(2, 80).plus(Money(0, 45))
    Money(3, 25)
    >>> [price, Money(0, 7)]
    [Money(3, 50), Money(0, 7)]
    """

    def __init__(self, dollars, cents):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def __str__(self):
        "*** YOUR CODE HERE ***"

    def __eq__(self, other):
        "*** YOUR CODE HERE ***"

    def plus(self, other):
        """Return the sum of this amount and the other amount."""
        "*** YOUR CODE HERE ***"
