# Week 12 Practice - Problem 18 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p18_read_and_rewrite_a_lazy_puzzle.py

"""
# Read and Rewrite: A Lazy Puzzle

The file below defines a function `puzzle`. It is correct, but neither its
name nor its docstring says what it computes. Its argument is a list of
integers, and it builds its whole result as a list.

Read it first. Trace `puzzle([3, 1, 4, 1])` by hand. Then say in one
sentence which item comes last in the result, and in one more sentence in
which order the other items come.

Then write the generator function `lazy_puzzle(iterable)`. It yields the
items of the list that `puzzle` returns for the same items, one after the
other: `list(lazy_puzzle(iterable))` is equal to `puzzle(list(iterable))`.

The generator is lazy. The iterable may be an iterator, and it may be a
series without end. The generator asks for the next item only when it
needs that item: when it has yielded `m` items, it has asked the iterable
for no more than `m + 1` items. So a list of all the items is no way to
begin. Decide first what the generator must remember between one `yield`
and the next.

The items are integers, and the series may be long.

## Restrictions

- Do not use `puzzle`.
- Do not use recursion; no function may call itself.
- Do not import anything.
"""


def puzzle(items):
    """Return a list that is made of the items of the list items.

    >>> puzzle([3, 1, 4, 1, 5, 9, 2, 6])
    [1, 3, 1, 4, 5, 2, 6, 9]
    >>> puzzle([2, 7, 1])
    [2, 1, 7]
    """
    if len(items) < 2:
        return list(items)
    if items[0] <= items[1]:
        return [items[0]] + puzzle(items[1:])
    return [items[1]] + puzzle([items[0]] + items[2:])


def lazy_puzzle(iterable):
    """Yield the items of puzzle(list(iterable)), one after the other.

    >>> list(lazy_puzzle([3, 1, 4, 1, 5, 9, 2, 6]))
    [1, 3, 1, 4, 5, 2, 6, 9]
    >>> reader = lazy_puzzle(7 * k % 10 + 1 for k in range(10 ** 9))
    >>> next(reader), next(reader), next(reader), next(reader)
    (1, 5, 2, 8)
    """
    "*** YOUR CODE HERE ***"
