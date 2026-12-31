# Week 10 Practice - Problem 4 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p04_a_table_of_totals.py

"""
# A Table of Totals

A shop writes down every sale as a pair `(name, amount)`: the name of what
was sold, and the amount of money. Write `totals(sales)`, which takes a
list of such pairs and returns a dictionary. Its keys are the names, and
the value of a name is the sum of all amounts with that name.

A name that occurs in no sale is not in the dictionary, and the list
`sales` stays as it is. The amounts are numbers, and they may be negative
(money that was paid back). The hidden tests do not look at the order of
the keys.

## Restrictions

- Do not import anything.
"""


def totals(sales):
    """Return a dictionary from each name in the list of pairs sales to the
    sum of the amounts with that name.

    >>> totals([("tea", 30), ("tea", 30)])
    {'tea': 60}
    >>> table = totals([("tea", 30), ("milk", 25), ("tea", 30)])
    >>> table["tea"], table["milk"], len(table)
    (60, 25, 2)
    >>> totals([])
    {}
    """
    "*** YOUR CODE HERE ***"
