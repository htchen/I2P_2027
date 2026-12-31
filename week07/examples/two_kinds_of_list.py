"""Week 7 example: a linked list and a Python list.

Both are sequences, and map, filter, and reduce exist for both. What differs
is the price of each operation.

Run this file:    python3 two_kinds_of_list.py
The file sicp.py must be in the same folder.

Read the two sets of three functions side by side. Then look at the counts
that the file prints at the end: they show where each representation is
cheap.
"""

from operator import add

from sicp import pair, first, rest, nil, is_nil, llist, to_list, show


# ---------------------------------------------------------------------------
# The three patterns on linked lists
# ---------------------------------------------------------------------------

def map_llist(f, s):
    """Return the linked list of f(x) for every item x of the linked list s.

    >>> map_llist(abs, llist(-1, 2, -3))
    pair(1, pair(2, pair(3, nil)))
    """
    if is_nil(s):
        return nil
    return pair(f(first(s)), map_llist(f, rest(s)))


def filter_llist(keep, s):
    """Return the linked list of the items x of s for which keep(x) is true.

    >>> filter_llist(is_odd, llist(1, 2, 3, 4, 5))
    pair(1, pair(3, pair(5, nil)))
    """
    if is_nil(s):
        return nil
    if keep(first(s)):
        return pair(first(s), filter_llist(keep, rest(s)))
    return filter_llist(keep, rest(s))


def reduce_llist(combine, s, start):
    """Combine start with the items of the linked list s, from left to right.

    >>> reduce_llist(add, llist(1, 2, 3, 4), 0)
    10
    """
    result = start
    while not is_nil(s):
        result = combine(result, first(s))
        s = rest(s)
    return result


# ---------------------------------------------------------------------------
# The three patterns on Python lists
# ---------------------------------------------------------------------------

def map_list(f, s):
    """Return the list of f(x) for every item x of the sequence s.

    >>> map_list(abs, [-1, 2, -3])
    [1, 2, 3]
    """
    return [f(x) for x in s]


def filter_list(keep, s):
    """Return the list of the items x of the sequence s for which keep(x) is true.

    >>> filter_list(is_odd, [1, 2, 3, 4, 5])
    [1, 3, 5]
    """
    return [x for x in s if keep(x)]


def reduce_list(combine, s, start):
    """Combine start with the items of the sequence s, from left to right.

    >>> reduce_list(add, [1, 2, 3, 4], 0)
    10
    """
    result = start
    for x in s:
        result = combine(result, x)
    return result


def square(x):
    """Return the square of x."""
    return x * x


def is_odd(x):
    """Return True if the integer x is odd."""
    return x % 2 == 1


# ---------------------------------------------------------------------------
# From one representation to the other
# ---------------------------------------------------------------------------

def from_python(items):
    """Return the linked list of the items of the Python list items.

    A linked list is built from its last item, so the loop goes backwards.

    >>> from_python([1, 2, 3])
    pair(1, pair(2, pair(3, nil)))
    >>> from_python([])
    nil
    """
    result = nil
    for x in items[::-1]:
        result = pair(x, result)
    return result


def to_python(s):
    """Return the Python list of the items of the linked list s.

    The function to_list of the module sicp does the same.

    >>> to_python(llist(1, 2, 3))
    [1, 2, 3]
    >>> to_python(nil)
    []
    """
    result = []
    while not is_nil(s):
        result = result + [first(s)]
        s = rest(s)
    return result


# ---------------------------------------------------------------------------
# What the operations cost
# ---------------------------------------------------------------------------

def steps_to_item(s, k):
    """Return the number of rest steps that lead to position k of a linked list.

    >>> steps_to_item(llist(3, 1, 4, 1, 5), 3)
    3
    """
    steps = 0
    while k > 0:
        s = rest(s)
        k = k - 1
        steps = steps + 1
    return steps


def copies_when_built_at_the_front(n):
    """Return how many items are copied while a Python list of n items is built
    with [x] + result, one item at a time.

    Every + makes a new list and copies all the items that are there already.

    >>> copies_when_built_at_the_front(4)
    6
    >>> copies_when_built_at_the_front(1000)
    499500
    """
    result, copied = [], 0
    for x in range(n):
        copied = copied + len(result)
        result = [x] + result
    return copied


linked = llist(1, 2, 3, 4, 5)
python = [1, 2, 3, 4, 5]

print("The same sequence in two representations")
print("  linked list:", linked, " or", show(linked))
print("  Python list:", python)

print()
print("The same pipeline on both: the sum of the squares of the odd items")
print("  linked list:",
      reduce_llist(add, map_llist(square, filter_llist(is_odd, linked)), 0))
print("  Python list:",
      reduce_list(add, map_list(square, filter_list(is_odd, python)), 0))

print()
print("From one to the other")
print("  from_python([1, 2, 3]) =", from_python([1, 2, 3]))
print("  to_python(linked) =", to_python(linked))
print("  to_list(linked)   =", to_list(linked))
print("  a comprehension over a linked list:", [x * 10 for x in to_list(linked)])

print()
print("Where each representation is cheap")
print("  the item at position 4:")
print("    linked list:", steps_to_item(linked, 4), "steps along the chain")
print("    Python list: 1 step, python[4] =", python[4])
print("  one more item at the front:")
print("    linked list: 1 new pair,", show(pair(0, linked)),
      "shares the pairs of the old list")
print("    Python list:", len(python), "items are copied for", [0] + python)
print("  a list of 1000 items that is built at the front, one item at a time:")
print("    linked list: 1000 pairs, nothing is copied")
print("    Python list:", copies_when_built_at_the_front(1000), "items are copied")
