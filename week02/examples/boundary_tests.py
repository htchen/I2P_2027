"""Week 2 example: testing a function that has cases.

A test function holds many assert statements. An assert statement does
nothing when its condition is true, and stops the program with an
AssertionError when it is false.

Run this file:    python3 boundary_tests.py

Then change one < into <= in ticket_price and run the file again to see an
assertion fail.
"""


def ticket_price(age):
    """Return the price of a museum ticket for a visitor of the given age.

    >>> ticket_price(5)
    0
    >>> ticket_price(6)
    150
    >>> ticket_price(40)
    300
    >>> ticket_price(65)
    150
    """
    if age < 6:
        return 0
    elif age < 18:
        return 150
    elif age < 65:
        return 300
    else:
        return 150


def ticket_price_off_by_one(age):
    """Return a ticket price, wrong for exactly one age.

    The first condition should be age < 6.

    >>> ticket_price_off_by_one(5)
    0
    >>> ticket_price_off_by_one(40)
    300
    """
    if age <= 6:
        return 0
    elif age < 18:
        return 150
    elif age < 65:
        return 300
    else:
        return 150


def is_leap_year(year):
    """Return whether year is a leap year in the Gregorian calendar.

    >>> is_leap_year(2028)
    True
    >>> is_leap_year(1900)
    False
    """
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def test_ticket_price():
    """Check ticket_price inside every case and on both sides of every boundary."""
    assert ticket_price(0) == 0
    assert ticket_price(5) == 0
    assert ticket_price(6) == 150
    assert ticket_price(17) == 150
    assert ticket_price(18) == 300
    assert ticket_price(64) == 300
    assert ticket_price(65) == 150
    assert ticket_price(90) == 150


def test_is_leap_year():
    """Check is_leap_year with one year for each part of the rule."""
    assert is_leap_year(2028), "an ordinary leap year"
    assert not is_leap_year(2027), "an ordinary year"
    assert not is_leap_year(1900), "a century that is not a leap year"
    assert is_leap_year(2000), "a century that is a leap year"


def compare(age):
    """Print the price for one age, from the correct and the wrong function."""
    print("  age", age, " correct:", ticket_price(age),
          " off by one:", ticket_price_off_by_one(age),
          " same:", ticket_price(age) == ticket_price_off_by_one(age))


test_ticket_price()
print("test_ticket_price(): all eight assertions hold")
test_is_leap_year()
print("test_is_leap_year(): all four assertions hold")

print()
print("Typical values do not show the bug in ticket_price_off_by_one")
compare(3)
compare(10)
compare(40)
compare(70)

print()
print("Only a test at the boundary shows it")
compare(5)
compare(6)
compare(7)
