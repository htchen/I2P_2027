"""Week 1 example: a function with a docstring and doctests.

The examples in the docstrings are run by:

    python3 -m doctest temperature.py        (shows only the demonstration below
                                              if every example passes)
    python3 -m doctest -v temperature.py     (lists every example)

Change 5 / 9 to 5 // 9 in to_celsius and run the doctests again to see what a
failed example looks like.
"""


def to_celsius(fahrenheit):
    """Return the Celsius temperature for a Fahrenheit temperature.

    >>> to_celsius(212)
    100.0
    >>> to_celsius(32)
    0.0
    >>> round(to_celsius(98.6), 1)
    37.0
    """
    return (fahrenheit - 32) * 5 / 9


def to_fahrenheit(celsius):
    """Return the Fahrenheit temperature for a Celsius temperature.

    >>> to_fahrenheit(100)
    212.0
    >>> to_fahrenheit(0)
    32.0
    >>> to_fahrenheit(-40)
    -40.0
    """
    return celsius * 9 / 5 + 32


print("Celsius for some Fahrenheit temperatures")
print("  212 F =", to_celsius(212), "C")
print("   32 F =", to_celsius(32), "C")
print("  -40 F =", to_celsius(-40), "C")

print()
print("Fahrenheit for some Celsius temperatures")
print("  100 C =", to_fahrenheit(100), "F")
print("   25 C =", to_fahrenheit(25), "F")

print()
print("Converting there and back gives the starting temperature")
print("  to_celsius(to_fahrenheit(25)) =", to_celsius(to_fahrenheit(25)))
