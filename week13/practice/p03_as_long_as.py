# Week 13 Practice - Problem 3 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p03_as_long_as.py

"""
# As Long As

Write `take_while(keep, s)`. `s` is a stream, and `keep` is a function of
one argument. The function returns a Python list of the items at the
beginning of `s` for which `keep` is true. The list ends before the first
item `x` for which `keep(x)` is false. What comes after that item is not
looked at, also if `keep` is true for it.

The stream may have no end. Then it has an item for which `keep` is false,
and the function must not compute anything behind that item: it is the
last item of `s` that is asked for. If the stream ends before such an item
comes, the list holds all its items. The list may be several thousand
items long.

The file gives you `integers_from`, to try your function with.
"""


from sicp import stream, stream_first, stream_rest, empty_stream


def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ... (Given.)"""
    return stream(n, lambda: integers_from(n + 1))


def take_while(keep, s):
    """Return the list of the items at the beginning of the stream s for which
    keep is true.

    >>> take_while(lambda x: x < 5, integers_from(1))
    [1, 2, 3, 4]
    >>> take_while(lambda x: x % 2 == 1, integers_from(1))
    [1]
    >>> take_while(lambda x: x > 0, integers_from(-2))
    []
    >>> s = integers_from(10)
    >>> take_while(lambda x: x * x < 150, s)
    [10, 11, 12]
    >>> s
    stream(10, stream(11, stream(12, stream(13, <promise>))))
    """
    "*** YOUR CODE HERE ***"
