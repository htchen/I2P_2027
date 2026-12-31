# Week 13 Practice - Problem 8 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p08_two_streams_in_turns.py

"""
# Two Streams in Turns

`stream_append` of the lecture never reaches its second stream when the
first one has no end. Write `interleave(s, t)`, which is fair to both. Its
result begins with the first item of `s`. Then comes the first item of
`t`, then the second item of `s`, the second item of `t`, and so on. When
one of the two streams ends, the result goes on with the items that are
left in the other one. Each of the two may have no end, and each may be
`empty_stream`.

The function looks no further than it is asked to. When `m` items of the
result have been computed, `s` and `t` together have computed no more than
`m + 1` items.

The file gives you `take` and `integers_from`.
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


def interleave(s, t):
    """Return the stream of the items of s and t in turns, and then of what is
    left of the longer one.

    >>> take(interleave(integers_from(1), integers_from(100)), 7)
    [1, 100, 2, 101, 3, 102, 4]
    >>> short = stream("a", lambda: stream("b", lambda: empty_stream))
    >>> take(interleave(short, integers_from(1)), 7)
    ['a', 1, 'b', 2, 3, 4, 5]
    >>> take(interleave(integers_from(1), short), 6)
    [1, 'a', 2, 'b', 3, 4]
    """
    "*** YOUR CODE HERE ***"
