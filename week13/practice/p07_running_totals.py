# Week 13 Practice - Problem 7 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p07_running_totals.py

"""
# Running Totals

Write `running(f, s)`. `s` is a stream with the items `x0, x1, x2, ...`,
and `f` is a function of two arguments. The result is the stream

```text
x0,  f(x0, x1),  f(f(x0, x1), x2),  f(f(f(x0, x1), x2), x3),  ...
```

Its first item is the first item of `s`. Every later item is `f` applied
to the item before it *in the result* and to the next item of `s`. With
addition for `f` these are the running totals of `s`, and with `max` each
item is the largest item of `s` so far.

The result has as many items as `s`. It has no end if `s` has none, and it
is `empty_stream` if `s` is. The function looks no further than it is
asked to: when `m` items of the result have been computed, `m` items of
`s` have been computed, and `f` has been called `m - 1` times.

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


def running(f, s):
    """Return the stream of the running results of f over the stream s.

    >>> take(running(lambda total, x: total + x, integers_from(1)), 6)
    [1, 3, 6, 10, 15, 21]
    >>> take(running(lambda number, digit: 10 * number + digit, integers_from(1)), 5)
    [1, 12, 123, 1234, 12345]
    >>> short = stream(3, lambda: stream(1, lambda: stream(4, lambda: empty_stream)))
    >>> take(running(max, short), 9)
    [3, 3, 4]
    >>> running(max, empty_stream)
    empty_stream
    """
    "*** YOUR CODE HERE ***"
