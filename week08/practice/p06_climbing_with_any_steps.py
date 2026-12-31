# Week 8 Practice - Problem 6 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p06_climbing_with_any_steps.py

"""
# Climbing with Any Steps

A staircase has `n` steps. With one move you climb a number of steps that
is in the tuple `steps`, for example 1 or 3 steps for `(1, 3)`. Two ways to
climb the staircase are different if their moves differ somewhere, so the
order of the moves matters: 1 then 3 is another way than 3 then 1.

Write two functions. `n` is a non-negative integer, and `steps` is a tuple
of different positive integers, in any order.

- `count_climbs(n, steps)` returns the number of ways to climb exactly `n`
  steps.
- `climbs(n, steps)` returns the list of all these ways. A way is the list
  of its moves. The ways that begin with `steps[0]` come first, then the
  ways that begin with `steps[1]`, and so on; the ways that begin with the
  same move are ordered by the rest of their moves, by the same rule.

A staircase of 0 steps is climbed in one way: with no moves. The hidden
tests of `count_climbs` have answers up to 6000, and the hidden tests of
`climbs` have at most 400 ways.

## Restrictions

- Your solution must be recursive.
"""


def count_climbs(n, steps):
    """Return the number of ways to climb n steps with moves from the tuple steps.

    >>> count_climbs(4, (1, 3))
    3
    >>> count_climbs(5, (1, 2))
    8
    >>> count_climbs(7, (3,))
    0
    """
    "*** YOUR CODE HERE ***"


def climbs(n, steps):
    """Return the list of all ways to climb n steps with moves from the tuple steps.

    >>> climbs(4, (1, 3))
    [[1, 1, 1, 1], [1, 3], [3, 1]]
    >>> climbs(4, (3, 1))
    [[3, 1], [1, 3], [1, 1, 1, 1]]
    >>> climbs(5, (3,))
    []
    """
    "*** YOUR CODE HERE ***"
