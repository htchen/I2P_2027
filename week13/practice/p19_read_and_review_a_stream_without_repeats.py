# Week 13 Practice - Problem 19 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p19_read_and_review_a_stream_without_repeats.py

"""
# Read and Review: A Stream without Repeats

The function `no_repeats` below takes a stream and returns the stream of
its items without every item that is equal to the item before it: from 3,
3, 5, 3, 3 it makes 3, 5, 3. It is right, and it is lazy: it asks for a
rest of its argument only when somebody asks for a rest of its result.

Six people have each changed `no_repeats`, and the results are
`no_repeats_a` to `no_repeats_f`. Each of them says: "my version returns
the same results." Read the six versions and review them.

In your answers a list stands for a stream. The list `[3, 3, 5]` is the
stream of the items 3, 3, and 5, which ends behind 5. The last item of a
list may be the string `"stop"`: `[3, 5, "stop"]` is a stream that begins
with 3 and 5 and cannot go on behind 5. Whoever asks for the rest behind 5
is stopped by an error, as with `stream(5, lambda: 1 / 0)`. At least one
integer stands before `"stop"`.

Think of a reader who calls a function with a stream, takes the first
item of the result, asks for the rest, takes its first item, and so on,
until the result ends or an error stops the reader. Two functions return
*the same results* for a stream if this reader gets the same items from
both, and is stopped by an error behind the same number of items, or is
not stopped by one at all. So the items are not all that counts: a version
that asks for a rest of its argument earlier than `no_repeats` does can
stop the reader earlier.

Below the functions, replace each `"?"`:

- by the string `"same"`, if the version returns the same results as
  `no_repeats` for every stream that such a list stands for;
- by a list that stands for a stream for which the version and
  `no_repeats` return different results, if it does not.

`change_a` belongs to `no_repeats_a`, `change_b` to `no_repeats_b`, and so
on. Do not change the functions.

Decide by reading first. Ask what each change does to a stream without
items, to a stream with equal items, and to a rest that nobody has asked
for. Then you may call the functions at the prompt, to test what you
think.

A list of yours has at most 5 items, and `"stop"` counts as one of them.
A list that shows the difference but is longer than it needs to be earns a
part of the points. The file gives you `take` and `stream_filter`.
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


def stream_filter(keep, s):
    """Return the stream of the items x of the stream s for which keep(x)
    is true. (Given.)"""
    while s is not empty_stream and not keep(stream_first(s)):
        s = stream_rest(s)
    if s is empty_stream:
        return empty_stream
    return stream(stream_first(s), lambda: stream_filter(keep, stream_rest(s)))


def no_repeats(s):
    """Return the stream of the items of the stream s, without every item
    that is equal to the item before it.

    >>> s = stream(3, lambda: stream(3, lambda: stream(5, lambda: empty_stream)))
    >>> take(no_repeats(s), 6)
    [3, 5]
    >>> stopped = stream(7, lambda: 1 / 0)
    >>> stream_first(no_repeats(stopped))
    7
    """
    if s is empty_stream:
        return empty_stream
    x = stream_first(s)

    def others():
        t = stream_rest(s)
        while t is not empty_stream and stream_first(t) == x:
            t = stream_rest(t)
        return no_repeats(t)

    return stream(x, others)


def no_repeats_a(s):
    """A changed version of no_repeats: the loop is in a function of its own."""
    def skip(t):
        while t is not empty_stream and stream_first(t) == x:
            t = stream_rest(t)
        return t

    if s is empty_stream:
        return empty_stream
    x = stream_first(s)
    return stream(x, lambda: no_repeats_a(skip(stream_rest(s))))


def no_repeats_b(s):
    """A changed version of no_repeats: the loop is before the return statement."""
    if s is empty_stream:
        return empty_stream
    x = stream_first(s)
    t = stream_rest(s)
    while t is not empty_stream and stream_first(t) == x:
        t = stream_rest(t)
    return stream(x, lambda: no_repeats_b(t))


def no_repeats_c(s):
    """A changed version of no_repeats: an if statement for the loop."""
    if s is empty_stream:
        return empty_stream
    x = stream_first(s)

    def others():
        t = stream_rest(s)
        if t is not empty_stream and stream_first(t) == x:
            t = stream_rest(t)
        return no_repeats_c(t)

    return stream(x, others)


def no_repeats_d(s):
    """A changed version of no_repeats: the end is looked for behind the loop."""
    x = stream_first(s)

    def others():
        t = stream_rest(s)
        while t is not empty_stream and stream_first(t) == x:
            t = stream_rest(t)
        if t is empty_stream:
            return empty_stream
        return no_repeats_d(t)

    return stream(x, others)


def no_repeats_e(s):
    """A changed version of no_repeats: an item is compared with the one before."""
    if s is empty_stream:
        return empty_stream

    def others():
        before, t = s, stream_rest(s)
        while t is not empty_stream and stream_first(t) == stream_first(before):
            before, t = t, stream_rest(t)
        return no_repeats_e(t)

    return stream(stream_first(s), others)


def no_repeats_f(s):
    """A changed version of no_repeats: a filter for the loop."""
    if s is empty_stream:
        return empty_stream
    x = stream_first(s)

    def others():
        return no_repeats_f(stream_filter(lambda y: y != x, stream_rest(s)))

    return stream(x, others)


change_a = "?"
change_b = "?"
change_c = "?"
change_d = "?"
change_e = "?"
change_f = "?"
