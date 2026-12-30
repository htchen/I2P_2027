"""Week 2 example: predicates, functions that return True or False.

Every body is a single return statement: the function returns the value of
a boolean expression directly.

Run the demonstration:      python3 predicates.py
Run the docstring examples: python3 -m doctest -v predicates.py
"""


def is_odd(n):
    """Return whether the integer n is odd.

    >>> is_odd(7)
    True
    >>> is_odd(10)
    False
    """
    return n % 2 == 1


def divides(d, n):
    """Return whether d divides n without a remainder. d is not zero.

    >>> divides(3, 12)
    True
    >>> divides(5, 12)
    False
    """
    return n % d == 0


def is_digit(n):
    """Return whether the integer n is one of 0, 1, ..., 9.

    >>> is_digit(0)
    True
    >>> is_digit(9)
    True
    >>> is_digit(10)
    False
    """
    return 0 <= n <= 9


def same_sign(a, b):
    """Return whether a and b are both positive or both negative.

    >>> same_sign(-2, -7)
    True
    >>> same_sign(-2, 7)
    False
    >>> same_sign(0, 3)
    False
    """
    return (a > 0 and b > 0) or (a < 0 and b < 0)


def is_leap_year(year):
    """Return whether year is a leap year in the Gregorian calendar.

    >>> is_leap_year(2028)
    True
    >>> is_leap_year(2027)
    False
    >>> is_leap_year(1900)
    False
    >>> is_leap_year(2000)
    True
    """
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def is_close(a, b):
    """Return whether the floats a and b differ by less than one millionth.

    >>> is_close(0.1 + 0.2, 0.3)
    True
    >>> is_close(0.3, 0.31)
    False
    """
    return abs(a - b) < 0.000001


def show_parts(year):
    """Print the value of each part of the leap-year rule for one year."""
    print(" ", year, " divisible by 4:", year % 4 == 0,
          " not by 100:", year % 100 != 0,
          " by 400:", year % 400 == 0,
          " leap year:", is_leap_year(year))


print("Predicates return boolean values")
print("  is_odd(7)       =", is_odd(7))
print("  is_odd(10)      =", is_odd(10))
print("  divides(3, 12)  =", divides(3, 12))
print("  divides(5, 12)  =", divides(5, 12))

print()
print("A call to a predicate can be combined with and, or, not")
print("  is_odd(7) and divides(7, 21)   =", is_odd(7) and divides(7, 21))
print("  is_digit(12) or is_odd(12)     =", is_digit(12) or is_odd(12))
print("  not is_digit(12)               =", not is_digit(12))

print()
print("The three parts of the leap-year rule, for four years")
show_parts(2028)
show_parts(2027)
show_parts(1900)
show_parts(2000)

print()
print("Zero is neither positive nor negative")
print("  same_sign(0, 3)  =", same_sign(0, 3))
print("  same_sign(0, 0)  =", same_sign(0, 0))

print()
print("Comparing floats")
print("  0.1 + 0.2 == 0.3           =", 0.1 + 0.2 == 0.3)
print("  is_close(0.1 + 0.2, 0.3)   =", is_close(0.1 + 0.2, 0.3))
