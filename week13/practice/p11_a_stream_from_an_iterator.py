# Week 13 Practice - Problem 11 - Intermediate (about 15 minutes)
# Check the examples:  python3 -m doctest p11_a_stream_from_an_iterator.py

"""
# A Stream from an Iterator

A generator can be read once. A stream keeps what it has computed, so it
can be read again. Write `as_stream(iterable)`, which gives a series of
the first kind the memory of the second. It returns the stream of the
items of the iterable, in order. The iterable may be a list, a string, a
range, or an iterator such as a generator, also one without end. If it has
no items, the result is `empty_stream`. An item may be any value, also
`None`.

The stream takes an item from the iterable only when the item is needed,
and it takes every item once. When `m` items of the stream have been
computed, `m` items have been taken from the iterable, however often the
stream has been read.

The file gives you `take`, to look at the beginning of a stream.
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


def as_stream(iterable):
    """Return the stream of the items of the iterable.

    >>> def loud(items):
    ...     for x in items:
    ...         print("taking", x)
    ...         yield x
    >>> s = as_stream(loud("abc"))
    taking a
    >>> take(s, 2)
    taking b
    ['a', 'b']
    >>> take(s, 2)
    ['a', 'b']
    >>> take(s, 5)
    taking c
    ['a', 'b', 'c']
    >>> take(as_stream(range(10, 20)), 3)
    [10, 11, 12]
    >>> as_stream([])
    empty_stream
    """
    "*** YOUR CODE HERE ***"
