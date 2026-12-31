# Week 12 Practice - Problem 2 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p02_multiples_without_end.py

"""
# Multiples Without End

Write the generator function `multiples(n)`. The generator that it returns
yields the multiples of the integer `n`: first `n` itself, then `2 * n`,
then `3 * n`, and so on. It never ends: whoever uses it decides how many
multiples to take.

Every call of `multiples` returns a new generator, which starts at `n`
again and has a place of its own.

## Restrictions

- Do not import anything.
"""


def multiples(n):
    """Yield n, 2 * n, 3 * n, ... without end.

    >>> threes = multiples(3)
    >>> next(threes)
    3
    >>> next(threes)
    6
    >>> [next(threes) for _ in range(4)]
    [9, 12, 15, 18]
    >>> tens = multiples(10)
    >>> next(tens), next(threes), next(tens)
    (10, 21, 20)
    """
    "*** YOUR CODE HERE ***"
