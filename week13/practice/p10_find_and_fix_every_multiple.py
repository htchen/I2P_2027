# Week 13 Practice - Problem 10 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_every_multiple.py

"""
# Find and Fix: Every Multiple

`multiples_from(a, d)` is supposed to return the stream, in increasing
order, of the multiples of `d` that are not smaller than `a`. `a` and `d`
are integers with `0 <= a <= 100000` and `1 <= d <= 100000`. The function
looks at the integers from `a` on, one at a time:

```python
def multiples_from(a, d):
    if a % d == 0:
        return stream(a, lambda: multiples_from(a + 1, d))
    return multiples_from(a + 1, d)
```

The function describes the right stream, and for many arguments it also
returns it. For others, Python stops it with an error. Do two things.

1. Bind the name `counterexample` to a list `[a, d]` of two integers in
   the ranges above for which the first three items of
   `multiples_from(a, d)` cannot be computed. The hidden test runs the
   function with your two numbers. Choose them so that it fails clearly:
   an error that hangs on the last few steps may not appear on another
   computer.
2. Write `fixed_multiples_from(a, d)`, which returns the right stream for
   all `a` and `d` in the ranges above. As a function on streams should,
   it computes the first item when it is called and every further item
   when that item is asked for.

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


counterexample = [10, 4]


def fixed_multiples_from(a, d):
    """Return the stream of the multiples of d that are not smaller than a.

    >>> take(fixed_multiples_from(10, 4), 5)
    [12, 16, 20, 24, 28]
    >>> take(fixed_multiples_from(0, 3), 4)
    [0, 3, 6, 9]
    >>> take(fixed_multiples_from(1, 50000), 3)
    [50000, 100000, 150000]
    >>> fixed_multiples_from(7, 5)
    stream(10, <promise>)
    """
    "*** YOUR CODE HERE ***"
