# Week 13 Practice - Problem 13 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p13_all_the_pairs.py

"""
# All the Pairs

`s` and `t` are two streams without end, with the items `s0, s1, s2, ...`
and `t0, t1, t2, ...`. Write `pairs(s, t)`. It returns the stream of the
tuples `(si, tj)` for all the positions with `i <= j`. Every such pair
stands somewhere in the stream, at a position that can be reached. The
order is this one: the pairs are sorted by `j`, and pairs with the same
`j` are sorted by `i`.

```text
(s0, t0),
(s0, t1), (s1, t1),
(s0, t2), (s1, t2), (s2, t2),
(s0, t3), (s1, t3), ...
```

The function looks no further than it must. When the last pair that has
been computed is one with `tj`, then no item behind `tj` has been computed
in `t`, and no item behind `sj` in `s`.

Two loops, one inside the other, would print these pairs. A stream cannot
loop without end. What the loops keep in their variables, your function
has to hand on in the arguments of a delayed call.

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


def pairs(s, t):
    """Return the stream of the tuples (si, tj) with i <= j, sorted by j and
    then by i.

    >>> take(pairs(integers_from(0), integers_from(0)), 7)
    [(0, 0), (0, 1), (1, 1), (0, 2), (1, 2), (2, 2), (0, 3)]
    >>> take(pairs(integers_from(1), integers_from(10)), 5)
    [(1, 10), (1, 11), (2, 11), (1, 12), (2, 12)]
    >>> s = integers_from(1)
    >>> take(pairs(s, s), 4)
    [(1, 1), (1, 2), (2, 2), (1, 3)]
    >>> s
    stream(1, stream(2, stream(3, <promise>)))
    """
    "*** YOUR CODE HERE ***"
