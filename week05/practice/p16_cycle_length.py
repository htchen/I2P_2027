# Week 5 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_cycle_length.py

"""
# Cycle Length

Start with a number `x` and apply a function `f` again and again: `x`,
`f(x)`, `f(f(x))`, and so on. If `f` can produce only finitely many
different values, the sequence must reach a value that it has had before.
From then on it goes round the same **cycle** forever.

For example, let `f(x)` be `(x * x + 1) % 255`, and start with 3. The
sequence is 3, 10, 101, 2, 5, 26, 167, 95, 101, 2, 5, ... The cycle is 101,
2, 5, 26, 167, 95, and its length is 6. The values 3 and 10 come before the
cycle and never return.

Write `cycle_length(f, x)`, which returns the number of values in the cycle
that the sequence enters. For the arguments that are used, the sequence
always enters a cycle. Up to a few hundred thousand applications of `f` may
be needed.

You have no means yet to remember all the values that you have seen. Two
values are enough. Let one walker go through the sequence one step at a
time, and a second walker two steps at a time, both starting from `x`. Once
both are in the cycle, the fast walker catches up with the slow one, and
they stand on the same value. That value is in the cycle. From a value in
the cycle the length is easy to count: walk on until you are back.

## Restrictions

- Do not import anything.
"""


def cycle_length(f, x):
    """Return the length of the cycle that x, f(x), f(f(x)), ... enters.

    >>> cycle_length(lambda x: (x * x + 1) % 255, 3)
    6
    >>> cycle_length(lambda x: (x + 1) % 10, 0)
    10
    >>> cycle_length(lambda x: x // 2, 100)
    1
    """
    "*** YOUR CODE HERE ***"
