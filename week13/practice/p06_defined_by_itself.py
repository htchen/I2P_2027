# Week 13 Practice - Problem 6 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p06_defined_by_itself.py

"""
# Defined by Itself

A stream can be described by a rule that its own items follow, as `fibs`
is in the lecture. Write `recurrence(a, b, p, q)`. It returns the stream
without end `x0, x1, x2, ...` in which

- `x0` is `a` and `x1` is `b`,
- every later item is `p` times the item before it plus `q` times the item
  before that one: `x2 = p * x1 + q * x0`, `x3 = p * x2 + q * x1`, and so
  on.

The four arguments are integers. `recurrence(0, 1, 1, 1)` is the stream of
the Fibonacci numbers.

The stream must be *defined by itself*: bind a name to
`stream(a, lambda: ...)`, and let that name stand inside the thunk. The
file gives you `add_streams` and `scale_stream` for this, and `take` to
look at a result. The restrictions below leave no other way: a function
that you write may not call itself, and you may not use a loop.

## Restrictions

- Do not use recursion; no function may call itself.
- Do not use loops or comprehensions.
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


def recurrence(a, b, p, q):
    """Return the stream that begins with a and b, in which every later item
    is p times the item before it plus q times the item before that one.

    >>> take(recurrence(0, 1, 1, 1), 10)
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    >>> take(recurrence(0, 1, 2, 1), 8)
    [0, 1, 2, 5, 12, 29, 70, 169]
    >>> take(recurrence(5, 8, 2, -1), 6)
    [5, 8, 11, 14, 17, 20]
    """
    "*** YOUR CODE HERE ***"
