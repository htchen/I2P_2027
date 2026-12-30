# Week 2 Practice - Problem 14 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p14_taxi_fare.py

"""
# Taxi Fare

A taxi fare depends on the length of the trip in metres and on the time of
day.

- The first 1000 metres, or any part of them, cost 70.
- The rest of the trip is charged in units of 250 metres, at 5 for each
  unit. A unit that has been started is charged in full: a trip of 1001
  metres and a trip of 1250 metres both cost 75, and a trip of 1251 metres
  costs 80.
- At night, 20 is added to the fare.

Write a function `taxi_fare(distance, at_night)` that returns the fare, an
integer. `distance` is a positive integer, and `at_night` is `True` or
`False`.

## Restrictions

- Do not use the `/` operator.
"""


def taxi_fare(distance, at_night):
    """Return the fare for a trip of the given length in metres.

    >>> taxi_fare(800, False)
    70
    >>> taxi_fare(1250, False)
    75
    >>> taxi_fare(3000, False)
    110
    >>> taxi_fare(3000, True)
    130
    """
    "*** YOUR CODE HERE ***"
