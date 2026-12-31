# Week 13 Practice - Problem 4 - Fundamental (about 6 minutes)
# Check the examples:  python3 -m doctest p04_apply_again_and_again.py

"""
# Apply Again and Again

Write `iterate(f, x)`. It returns the stream without end

```text
x,  f(x),  f(f(x)),  f(f(f(x))),  ...
```

Its first item is `x`, and every later item is `f` applied to the item
before it.

Making the stream does not call `f`. Each further item costs one call of
`f`: when `m` items of the stream have been computed, `f` has been called
`m - 1` times.

The file gives you `take`, to look at the beginning of a stream.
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


def iterate(f, x):
    """Return the stream x, f(x), f(f(x)), ...

    >>> take(iterate(lambda x: 2 * x, 1), 8)
    [1, 2, 4, 8, 16, 32, 64, 128]
    >>> take(iterate(lambda word: word + "!", "hey"), 3)
    ['hey', 'hey!', 'hey!!']
    >>> iterate(lambda x: 1 / 0, 5)
    stream(5, <promise>)
    """
    "*** YOUR CODE HERE ***"
