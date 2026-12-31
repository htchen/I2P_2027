# Week 13 Practice - Problem 12 - Intermediate (about 22 minutes)
# Check the examples:  python3 -m doctest p12_numbers_with_small_factors.py

"""
# Numbers with Small Factors

Write two functions.

`merge(s, t)` takes two streams of numbers. Each of them is in increasing
order and has no number twice, and each may have an end or not. The result
is the stream of all the numbers of both, in increasing order and again
without a number twice: a number that stands in both streams stands once
in the result. The function looks no further than it must. When `m` items
of the result have been computed, `s` and `t` together have computed at
most one item that is not among them.

`smooth(factors)` takes a list of one or more different integers, each of
them 2 or larger. It returns the stream, in increasing order, of all the
positive integers that are a product of numbers of the list. A number of
the list may be used in a product as often as you like, or not at all, so
the first item is 1, the product of no numbers. `smooth([2, 3, 5])` begins
with 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16. The numbers 7, 11, 13, and 14
are missing, because they have a factor that is not in the list.

A test of every integer in turn is too slow, because these numbers soon
lie far apart. Describe the stream by itself instead: it begins with 1,
and when `x` is in the stream, then so is `x` times each number of the
list.

The file gives you `take`, `integers_from`, and `scale_stream`.
"""


from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ... (Given.)"""
    return stream(n, lambda: integers_from(n + 1))


def scale_stream(s, k):
    """Return the stream of the items of the stream s, each multiplied by k.
    (Given.)"""
    if s is empty_stream:
        return empty_stream
    return stream(stream_first(s) * k, lambda: scale_stream(stream_rest(s), k))


def merge(s, t):
    """Return the stream of the numbers of the increasing streams s and t, in
    increasing order, each number once.

    >>> twos = scale_stream(integers_from(1), 2)
    >>> threes = scale_stream(integers_from(1), 3)
    >>> take(merge(twos, threes), 8)
    [2, 3, 4, 6, 8, 9, 10, 12]
    >>> short = stream(5, lambda: stream(7, lambda: empty_stream))
    >>> take(merge(short, twos), 7)
    [2, 4, 5, 6, 7, 8, 10]
    """
    "*** YOUR CODE HERE ***"


def smooth(factors):
    """Return the stream of the positive integers that are products of numbers
    of the list factors, in increasing order.

    >>> take(smooth([2, 3, 5]), 12)
    [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16]
    >>> take(smooth([2]), 8)
    [1, 2, 4, 8, 16, 32, 64, 128]
    >>> take(smooth([3, 7]), 8)
    [1, 3, 7, 9, 21, 27, 49, 63]
    """
    "*** YOUR CODE HERE ***"
