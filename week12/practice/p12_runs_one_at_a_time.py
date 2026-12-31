# Week 12 Practice - Problem 12 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p12_runs_one_at_a_time.py

"""
# Runs, One at a Time

A *run* is a stretch of equal items that stand next to each other. The
series 1, 1, 2, 2, 2, 3 has three runs: two times 1, three times 2, and
one time 3.

Write the generator function `runs(iterable)`. For every run it yields a
tuple `(item, count)`: the first item of the run and the number of items
in the run. Two items belong to one run if they are equal with `==`. A
value that comes again later, after another value, starts a new run.

The items may be any values, also `None`. The iterable may be an iterator
without end, so the generator yields a run as soon as the run is over: at
that moment it has asked for the items of the run and for one more item,
and for nothing after that.

## Restrictions

- Do not import anything.
"""


def runs(iterable):
    """Yield (item, count) for each run of equal neighbours in the iterable.

    >>> list(runs([1, 1, 2, 2, 2, 3]))
    [(1, 2), (2, 3), (3, 1)]
    >>> list(runs("aaabccaa"))
    [('a', 3), ('b', 1), ('c', 2), ('a', 2)]
    >>> tens = runs(k // 10 for k in range(10 ** 9))
    >>> next(tens), next(tens)
    ((0, 10), (1, 10))
    """
    "*** YOUR CODE HERE ***"
