# Week 13 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_series_without_end.py

"""
# Series without End

A stream of numbers `a0, a1, a2, ...` without end can stand for a *power
series*, which is a polynomial that does not stop:

```text
a0 + a1*x + a2*x^2 + a3*x^3 + ...
```

The numbers are its coefficients. Two series are added coefficient by
coefficient, and that is `add_streams`. Write the two functions that
multiply and divide.

`mul_series(s, t)` returns the series that is the product of the series
`s` and `t`. As with polynomials, its coefficient at position `n` is the
sum of all the products of a coefficient of `s` at a position `i` and a
coefficient of `t` at a position `j` with `i + j = n`.

`invert_series(s)` returns the series `r` for which the product of `s` and
`r` is the series 1, 0, 0, 0, ... The first coefficient of `s` is 1.

Both functions must be lazy enough to stand in the definition of a stream
by itself. When `m` coefficients of a result have been computed, no more
than `m` coefficients of an argument have been computed. The hidden tests
ask for 60 coefficients at most.

The file gives you `take`, `add_streams`, and `scale_stream`. A way to
find the two definitions: write `s` as its first coefficient plus `x`
times the series of the rest of `s`, and multiply out.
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


def add_streams(s, t):
    """Return the stream of the sums of the items of s and t at the same
    positions. (Given.)"""
    if s is empty_stream or t is empty_stream:
        return empty_stream
    return stream(stream_first(s) + stream_first(t),
                  lambda: add_streams(stream_rest(s), stream_rest(t)))


def scale_stream(s, k):
    """Return the stream of the items of the stream s, each multiplied by k.
    (Given.)"""
    if s is empty_stream:
        return empty_stream
    return stream(stream_first(s) * k, lambda: scale_stream(stream_rest(s), k))


def mul_series(s, t):
    """Return the product of the series s and t.

    >>> ones = stream(1, lambda: ones)
    >>> take(mul_series(ones, ones), 6)
    [1, 2, 3, 4, 5, 6]
    >>> catalan = stream(1, lambda: mul_series(catalan, catalan))
    >>> take(catalan, 8)
    [1, 1, 2, 5, 14, 42, 132, 429]
    """
    "*** YOUR CODE HERE ***"


def invert_series(s):
    """Return the series whose product with the series s is 1, 0, 0, ... The
    first coefficient of s is 1.

    >>> zeros = stream(0, lambda: zeros)
    >>> one_minus_x = stream(1, lambda: stream(-1, lambda: zeros))
    >>> take(invert_series(one_minus_x), 5)
    [1, 1, 1, 1, 1]
    >>> ones = stream(1, lambda: ones)
    >>> take(invert_series(ones), 5)
    [1, -1, 0, 0, 0]
    """
    "*** YOUR CODE HERE ***"
