# Week 12 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_two_readers_of_one_iterator.py

"""
# Two Readers of One Iterator

An iterator gives its items once. Sometimes two parts of a program both
need all the items, and each wants to read at its own speed.

Write `split(iterable)`, which returns a tuple of two iterators. Each of
the two gives all the items of the iterable, in order, and the two are
read independently: one may be far ahead of the other, and either may be
read first.

The iterable may be an iterator, which can be read only once, and it may
have no end. So `split` asks it for an item only at the moment when one of
the two readers needs an item that was not asked for before. An item that
one reader has had and the other one has not must be kept until the other
one takes it. When the items come to an end, both readers end.

Every call of `split` makes two readers of its own. Plan before you write:
where do the items wait, and which names do the two readers share?

## Restrictions

- Do not import anything.
"""


def split(iterable):
    """Return two iterators that each give all the items of the iterable.

    >>> fast, slow = split(iter("abcd"))
    >>> next(fast), next(fast), next(fast)
    ('a', 'b', 'c')
    >>> next(slow)
    'a'
    >>> list(fast), list(slow)
    (['d'], ['b', 'c', 'd'])
    >>> behind, ahead = split(k * k for k in range(10 ** 9))
    >>> next(ahead)
    0
    >>> [next(ahead) - next(behind) for _ in range(5)]
    [1, 3, 5, 7, 9]
    """
    "*** YOUR CODE HERE ***"
