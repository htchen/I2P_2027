"""Week 2 example: conditional statements and conditional expressions.

The absolute value is written in three ways. Then two case analyses show
why the order of the clauses matters.

Run the demonstration:      python3 conditionals.py
Run the docstring examples: python3 -m doctest -v conditionals.py
"""


def absolute_value_three_clauses(x):
    """Return the absolute value of x, with one clause for each case.

    >>> absolute_value_three_clauses(-3)
    3
    >>> absolute_value_three_clauses(0)
    0
    >>> absolute_value_three_clauses(2.5)
    2.5
    """
    if x > 0:
        return x
    elif x == 0:
        return 0
    else:
        return -x


def absolute_value_two_clauses(x):
    """Return the absolute value of x, with an if clause and an else clause.

    >>> absolute_value_two_clauses(-3)
    3
    >>> absolute_value_two_clauses(0)
    0
    """
    if x < 0:
        return -x
    else:
        return x


def absolute_value_expression(x):
    """Return the absolute value of x, with a conditional expression.

    >>> absolute_value_expression(-3)
    3
    >>> absolute_value_expression(2.5)
    2.5
    """
    return -x if x < 0 else x


def parity(n):
    """Return the string "even" or "odd" for the integer n.

    >>> parity(10)
    'even'
    >>> parity(7)
    'odd'
    """
    return "even" if n % 2 == 0 else "odd"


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


def ticket_price_wrong_order(age):
    """Return a ticket price, with the clauses in an order that does not work.

    The first condition is true for every age below 65, so the next two
    clauses can never be chosen.

    >>> ticket_price_wrong_order(40)
    300
    >>> ticket_price_wrong_order(3)
    300
    """
    if age < 65:
        return 300
    elif age < 18:
        return 150
    elif age < 6:
        return 0
    else:
        return 150


def water_state(celsius):
    """Return the state of water at a temperature in degrees Celsius.

    >>> water_state(0)
    'ice'
    >>> water_state(20)
    'liquid'
    >>> water_state(100)
    'steam'
    """
    if celsius <= 0:
        return "ice"
    elif celsius < 100:
        return "liquid"
    else:
        return "steam"


def show_prices(age):
    """Print the price for one age, from the correct and the wrong function."""
    print("  age", age, " correct:", ticket_price(age),
          " wrong order:", ticket_price_wrong_order(age))


print("The absolute value, three ways")
print("  three clauses:          ", absolute_value_three_clauses(-3),
      absolute_value_three_clauses(0), absolute_value_three_clauses(2.5))
print("  two clauses:            ", absolute_value_two_clauses(-3),
      absolute_value_two_clauses(0), absolute_value_two_clauses(2.5))
print("  conditional expression: ", absolute_value_expression(-3),
      absolute_value_expression(0), absolute_value_expression(2.5))

print()
print("A string as a result")
print("  parity(10) =", parity(10))
print("  parity(7)  =", parity(7))

print()
print("The order of the clauses matters")
show_prices(3)
show_prices(10)
show_prices(40)
show_prices(70)

print()
print("Both sides of each boundary")
print("  water_state(0)   =", water_state(0))
print("  water_state(1)   =", water_state(1))
print("  water_state(99)  =", water_state(99))
print("  water_state(100) =", water_state(100))
