"""Week 13 example: a list, a generator, and a stream for one task.

The task: the squares of the integers from 1 on that leave the remainder
1 when divided by 7. It is solved three times. A list must be told how
far to go. A generator computes on demand and can be read once. A stream
computes on demand, keeps what it has computed, and can be read again.

Run this file:    python3 streams_and_generators.py

Before you run it: each version is asked twice for its first four items.
A counter notes every square that is computed. How many squares does each
version compute for the two requests together?
"""

from sicp import stream, stream_first, stream_rest, empty_stream

squared = []    # the numbers that have been squared so far


def square(x):
    """Return the square of x, and note x in the list squared."""
    squared.append(x)
    return x * x


# ----- a list: everything at once, up to a bound -----

def good_squares_list(bound):
    """Return the list of the squares of 1, 2, ..., bound that leave the
    remainder 1 when divided by 7.

    >>> good_squares_list(10)
    [1, 36, 64]
    """
    return [y for y in [square(x) for x in range(1, bound + 1)] if y % 7 == 1]


# ----- a generator: one item at a time, once -----

def good_squares_generator():
    """Yield the squares of 1, 2, 3, ... that leave the remainder 1 when
    divided by 7.

    >>> g = good_squares_generator()
    >>> next(g), next(g), next(g)
    (1, 36, 64)
    """
    x = 1
    while True:
        y = square(x)
        if y % 7 == 1:
            yield y
        x = x + 1


def take_from(iterator, n):
    """Return the list of the next n items of the iterator.

    >>> take_from(iter("stream"), 3)
    ['s', 't', 'r']
    """
    return [next(iterator) for _ in range(n)]


# ----- a stream: one item at a time, and kept -----

def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ..."""
    return stream(n, lambda: integers_from(n + 1))


def stream_map(f, s):
    """Return the stream of f(x) for the items x of the stream s."""
    if s is empty_stream:
        return empty_stream
    return stream(f(stream_first(s)), lambda: stream_map(f, stream_rest(s)))


def stream_filter(keep, s):
    """Return the stream of the items x of the stream s for which keep(x)
    is true."""
    while s is not empty_stream and not keep(stream_first(s)):
        s = stream_rest(s)
    if s is empty_stream:
        return empty_stream
    return stream(stream_first(s), lambda: stream_filter(keep, stream_rest(s)))


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n."""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def good_squares_stream():
    """Return the stream of the squares of 1, 2, 3, ... that leave the
    remainder 1 when divided by 7.

    >>> take(good_squares_stream(), 3)
    [1, 36, 64]
    """
    return stream_filter(lambda y: y % 7 == 1, stream_map(square, integers_from(1)))


# ----- from one to the other -----

def items(s):
    """Yield the items of the stream s, one after the other.

    >>> walk = items(stream_map(lambda x: 2 * x, integers_from(1)))
    >>> next(walk), next(walk), next(walk)
    (2, 4, 6)
    """
    while s is not empty_stream:
        yield stream_first(s)
        s = stream_rest(s)


def first_above(bound, s):
    """Return the first item of the stream s that is greater than bound. It
    uses a for statement over the generator items(s).

    >>> first_above(40, stream_map(lambda x: x * x, integers_from(1)))
    49
    """
    for x in items(s):
        if x > bound:
            return x


print("A list: the bound must be known in advance")
squared.clear()
as_list = good_squares_list(20)
print("  good_squares_list(20):", as_list)
print("  first four, twice:", as_list[:4], as_list[:4])
print("  squares computed:", len(squared), "(all twenty, whether needed or not)")

print()
print("A generator: on demand, and read once")
squared.clear()
g = good_squares_generator()
print("  first four:", take_from(g, 4))
print("  the same request again gives the next four:", take_from(g, 4))
print("  squares computed:", len(squared))
squared.clear()
g = good_squares_generator()
h = good_squares_generator()
print("  two generators, four items each:", take_from(g, 4), take_from(h, 4))
print("  squares computed:", len(squared), "(every item was computed twice)")

print()
print("A stream: on demand, and kept")
squared.clear()
s = good_squares_stream()
print("  first four:", take(s, 4))
print("  the same request again:", take(s, 4))
print("  squares computed:", len(squared), "(the second request computed nothing)")
print("  the stream now:", s)

print()
print("A for statement over a stream, through a generator")
print("  the first good square above 500:", first_above(500, s))
print("  the first good square above 5000:", first_above(5000, s))
print("  numbers squared so far:", len(squared), "and none of them twice:",
      len(squared) == len(set(squared)))
