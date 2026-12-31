"""Week 13 example: streams without end, and streams defined by themselves.

A function that calls itself inside a thunk describes a stream without
end: integers_from. A stream can also be defined by itself, with no
function at all: the name of the stream stands in the thunk for its own
rest. The name is looked up when the rest is computed, and each item
needs only items that come before it.

Run this file:    python3 infinite_streams.py

Before you run it: the stream `mystery` below begins with 1, and its rest
is add_streams(mystery, mystery). What are its first six items?
"""

from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n.

    >>> take(integers_from(3), 4)
    [3, 4, 5, 6]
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

    >>> stream_ref(integers_from(0), 1000)
    1000
    """
    while n > 0:
        s = stream_rest(s)
        n = n - 1
    return stream_first(s)


def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ..."""
    return stream(n, lambda: integers_from(n + 1))


def stream_map(f, s):
    """Return the stream of f(x) for the items x of the stream s.

    >>> take(stream_map(lambda x: x % 3, integers_from(0)), 7)
    [0, 1, 2, 0, 1, 2, 0]
    """
    if s is empty_stream:
        return empty_stream
    return stream(f(stream_first(s)), lambda: stream_map(f, stream_rest(s)))


def add_streams(s, t):
    """Return the stream of the sums of the items of s and t at the same
    positions.

    >>> take(add_streams(integers_from(1), integers_from(100)), 3)
    [101, 103, 105]
    """
    if s is empty_stream or t is empty_stream:
        return empty_stream
    return stream(stream_first(s) + stream_first(t),
                  lambda: add_streams(stream_rest(s), stream_rest(t)))


def mul_streams(s, t):
    """Return the stream of the products of the items of s and t at the same
    positions.

    >>> take(mul_streams(integers_from(1), integers_from(2)), 4)
    [2, 6, 12, 20]
    """
    if s is empty_stream or t is empty_stream:
        return empty_stream
    return stream(stream_first(s) * stream_first(t),
                  lambda: mul_streams(stream_rest(s), stream_rest(t)))


def scale_stream(s, k):
    """Return the stream of the items of the stream s, each multiplied by k.

    >>> take(scale_stream(integers_from(1), 7), 4)
    [7, 14, 21, 28]
    """
    return stream_map(lambda x: x * k, s)


def repeat_forever(x):
    """Return the stream x, x, x, ..., which is one pair whose rest is the
    pair itself.

    >>> sevens = repeat_forever(7)
    >>> take(sevens, 4)
    [7, 7, 7, 7]
    >>> sevens
    stream(7, <this stream again>)
    """
    s = stream(x, lambda: s)
    return s


def balances(balance, amounts):
    """Return the stream of the balances of an account: the balance at the
    start, and the balance after each amount of the stream amounts has
    been withdrawn.

    >>> take(balances(100, repeat_forever(30)), 5)
    [100, 70, 40, 10, -20]
    """
    if amounts is empty_stream:
        return stream(balance, lambda: empty_stream)
    return stream(balance, lambda: balances(balance - stream_first(amounts),
                                            stream_rest(amounts)))


# Streams that are defined by themselves. Each name stands in the thunk of
# its own definition.

ones = stream(1, lambda: ones)

integers = stream(1, lambda: add_streams(ones, integers))

fibs = stream(0, lambda: stream(1, lambda: add_streams(fibs, stream_rest(fibs))))

doubles = stream(1, lambda: scale_stream(doubles, 2))

factorials = stream(1, lambda: mul_streams(factorials, integers_from(2)))

# The triangle numbers 1, 3, 6, 10, ...: each is the one before it plus the
# next integer.
triangles = stream(1, lambda: add_streams(triangles, integers_from(2)))

# The squares 1, 4, 9, 16, ...: each is the one before it plus the next odd
# number.
odds = stream(1, lambda: stream_map(lambda x: x + 2, odds))
squares = stream(1, lambda: add_streams(squares, stream_rest(odds)))

mystery = stream(1, lambda: add_streams(mystery, mystery))


print("A function that calls itself in a thunk")
print("  integers_from(10):", take(integers_from(10), 8))
print("  its item at position 100000:", stream_ref(integers_from(10), 100000))

print()
print("Streams that are defined by themselves")
print("  ones:", take(ones, 8))
print("  integers:", take(integers, 8))
print("  fibs:", take(fibs, 14))
print("  doubles:", take(doubles, 11))
print("  factorials:", take(factorials, 8))
print("  triangles:", take(triangles, 8))
print("  odds:", take(odds, 8))
print("  squares:", take(squares, 8))
print("  mystery:", take(mystery, 6))

print()
print("How far has each been computed?")
print("  ones:", ones)
print("  fibs:", fibs)
print("  the 200th Fibonacci number:", stream_ref(fibs, 200))
print("  It was computed with one addition for each item, because the stream")
print("  keeps its items. A second request computes nothing:", stream_ref(fibs, 200))

print()
print("A stream of states: an account without assignment")
print("  the amounts withdrawn:", take(scale_stream(integers, 10), 6))
print("  the balances:", take(balances(200, scale_stream(integers, 10)), 7))
