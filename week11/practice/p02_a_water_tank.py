# Week 11 Practice - Problem 2 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p02_a_water_tank.py

"""
# A Water Tank

Write the class `Tank`. A tank holds water, up to its capacity. Both
numbers are whole litres.

- `Tank(capacity)` makes an empty tank. It has two attributes: `capacity`,
  the number that was given, and `level`, the number of litres in the tank,
  which is 0 at first.
- `tank.fill(litres)` pours that many litres into the tank. The tank takes
  what fits, and the rest runs over. The method returns the number of
  litres that ran over, which is 0 if everything fitted.
- `tank.drain(litres)` takes that many litres out of the tank, or all the
  water if the tank holds less. The method returns the number of litres
  that came out.
- `tank.is_full()` returns `True` if the tank holds as much as its
  capacity, and `False` otherwise.

The arguments of `fill` and `drain` are never negative. Every tank has a
level of its own.
"""


class Tank:
    """A tank that holds water, up to its capacity.

    >>> tank = Tank(50)
    >>> tank.fill(30)
    0
    >>> tank.level
    30
    >>> tank.fill(30)
    10
    >>> tank.level, tank.is_full()
    (50, True)
    >>> tank.drain(20)
    20
    >>> tank.drain(100)
    30
    >>> tank.level, tank.capacity, tank.is_full()
    (0, 50, False)
    """

    def __init__(self, capacity):
        "*** YOUR CODE HERE ***"

    def fill(self, litres):
        """Pour litres into the tank. Return what ran over."""
        "*** YOUR CODE HERE ***"

    def drain(self, litres):
        """Take litres out of the tank. Return what came out."""
        "*** YOUR CODE HERE ***"

    def is_full(self):
        """Return True if the tank holds as much as its capacity."""
        "*** YOUR CODE HERE ***"
