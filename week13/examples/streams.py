"""Week 13 example: streams, from a pair and a promise.

A stream is the empty stream, or a first item and a promise for the rest.
This file builds streams twice. The first representation is the one that
the lecture derives: a pair of the module sicp whose rest is a promise.
The second is the stream of the module sicp itself. The functions above
the barrier (integers_from, take, stream_map, and the others) use only
stream, stream_first, stream_rest, and empty_stream, so they work with
both, and the demonstration runs once with each.

Run this file:    python3 streams.py

Before you run it: integers_from(1) is a stream without end. How many of
its items have been computed after stream_ref(s, 4) and then take(s, 3)?
The demonstration counts them.
"""

from sicp import pair, first, rest, nil
from sicp import stream, stream_first, stream_rest, empty_stream

of_the_module = stream, stream_first, stream_rest, empty_stream


# ----- the first representation: a pair and a promise -----

def make_promise(compute):
    """Return a function without parameters. Its first call returns
    compute(), and every later call returns that same value."""
    done = False
    value = None

    def force():
        nonlocal done, value
        if not done:
            value = compute()
            done = True
        return value

    return force


empty_a = nil


def stream_a(a, compute_rest):
    """Return the stream whose first item is a and whose rest is the value
    of compute_rest(), computed when the rest is first asked for.

    >>> s = stream_a(1, lambda: stream_a(2, lambda: empty_a))
    >>> stream_first_a(s)
    1
    >>> stream_first_a(stream_rest_a(s))
    2
    >>> stream_rest_a(stream_rest_a(s))
    nil
    """
    return pair(a, make_promise(compute_rest))


def stream_first_a(s):
    """Return the first item of the stream s."""
    return first(s)


def stream_rest_a(s):
    """Return the rest of the stream s: force the promise."""
    return rest(s)()


# ----- above the barrier: functions for every representation -----

computed = []    # the items that integers_from has computed


def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ... Each item
    that is computed is noted in the list computed.

    >>> s = integers_from(5)
    >>> stream_first(stream_rest(stream_rest(s)))
    7
    """
    computed.append(n)
    return stream(n, lambda: integers_from(n + 1))


def stream_range(a, b):
    """Return the stream of the integers a, a + 1, ..., b - 1.

    >>> take(stream_range(3, 7), 10)
    [3, 4, 5, 6]
    """
    if a >= b:
        return empty_stream
    return stream(a, lambda: stream_range(a + 1, b))


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n.

    >>> take(integers_from(10), 4)
    [10, 11, 12, 13]
    >>> take(stream_range(1, 3), 5)
    [1, 2]
    """
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def stream_ref(s, n):
    """Return the item at position n of the stream s (the first has
    position 0).

    >>> stream_ref(integers_from(1), 2000)
    2001
    """
    while n > 0:
        s = stream_rest(s)
        n = n - 1
    return stream_first(s)


def stream_map(f, s):
    """Return the stream of f(x) for the items x of the stream s.

    >>> take(stream_map(lambda x: x * x, integers_from(1)), 5)
    [1, 4, 9, 16, 25]
    """
    if s is empty_stream:
        return empty_stream
    return stream(f(stream_first(s)), lambda: stream_map(f, stream_rest(s)))


def stream_filter(keep, s):
    """Return the stream of the items x of the stream s for which keep(x)
    is true.

    >>> take(stream_filter(lambda x: x % 5 == 0, integers_from(1)), 4)
    [5, 10, 15, 20]
    >>> take(stream_filter(lambda x: x > 7, stream_range(0, 10)), 4)
    [8, 9]
    """
    while s is not empty_stream and not keep(stream_first(s)):
        s = stream_rest(s)
    if s is empty_stream:
        return empty_stream
    return stream(stream_first(s), lambda: stream_filter(keep, stream_rest(s)))


def length(s):
    """Return the number of items of a stream that ends.

    >>> length(stream_range(0, 500))
    500
    >>> length(empty_stream)
    0
    """
    count = 0
    while s is not empty_stream:
        count = count + 1
        s = stream_rest(s)
    return count


def demonstration():
    computed.clear()
    s = integers_from(1)
    print("  after s = integers_from(1), computed:", computed)
    print("  stream_ref(s, 4):", stream_ref(s, 4), "| computed:", computed)
    print("  take(s, 3):", take(s, 3), "| computed:", computed)
    print("  take(s, 7):", take(s, 7), "| computed:", computed)

    computed.clear()
    odd_squares = stream_filter(lambda x: x % 2 == 1,
                                stream_map(lambda x: x * x, integers_from(1)))
    print("  the first five odd squares:", take(odd_squares, 5))
    print("  integers that were computed for them:", len(computed))
    print("  the 300th odd square:", stream_ref(odd_squares, 299))
    print("  the multiples of 7 below 50:",
          take(stream_filter(lambda x: x % 7 == 0, stream_range(1, 50)), 100))
    print("  the length of stream_range(0, 5000):", length(stream_range(0, 5000)))


print("With a stream that is a pair and a promise")
stream, stream_first, stream_rest, empty_stream = (
    stream_a, stream_first_a, stream_rest_a, empty_a)
demonstration()

print()
print("With the streams of the module sicp")
stream, stream_first, stream_rest, empty_stream = of_the_module
demonstration()

print()
print("The streams of the module display how far they have been computed")
s = integers_from(1)
print("  s = integers_from(1):", s)
print("  stream_ref(s, 3):", stream_ref(s, 3))
print("  s:", s)
t = stream_map(lambda x: 10 * x, s)
print("  t = stream_map(lambda x: 10 * x, s):", t)
print("  take(t, 6):", take(t, 6))
print("  s:", s)
short = stream_range(1, 3)
print("  short = stream_range(1, 3):", short)
print("  take(short, 5):", take(short, 5), "| short:", short)
print("  length(short):", length(short), "| short:", short)
