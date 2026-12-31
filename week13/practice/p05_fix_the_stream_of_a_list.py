# Week 13 Practice - Problem 5 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p05_fix_the_stream_of_a_list.py

"""
# Fix the Stream of a List

`stream_of(items)` is meant to return the stream of the items of a Python
list, in the order of the list. For an empty list it returns
`empty_stream`.

The function below builds the stream from the back. It starts with the
empty stream and puts one item after the other in front of it. But the
stream that it returns is wrong for almost every list. Try it, and look at
the display of the result. Find the mistake and correct it. Change as
little as you can.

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


def stream_of(items):
    """Return the stream of the items of the list items.

    >>> take(stream_of([1, 2, 3]), 5)
    [1, 2, 3]
    >>> s = stream_of(["a", "b"])
    >>> take(s, 5)
    ['a', 'b']
    >>> s
    stream('a', stream('b', empty_stream))
    >>> stream_of([])
    empty_stream
    """
    s = empty_stream
    k = len(items)
    while k > 0:
        k = k - 1
        s = stream(items[k], lambda: s)
    return s
