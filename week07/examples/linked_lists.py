"""Week 7 example: linked lists.

A linked list is the empty list nil, or a pair of an item and a linked list.
Every function in this file follows these two cases.

Run this file:    python3 linked_lists.py
The file sicp.py must be in the same folder.

Read each function and name its base case. Then change the lists at the
bottom of the file and run it again.
"""

from sicp import pair, first, rest, nil, is_nil, llist, show


# ---------------------------------------------------------------------------
# Functions that read a list
# ---------------------------------------------------------------------------

def length(s):
    """Return the number of items of the linked list s.

    >>> length(llist(3, 1, 4))
    3
    >>> length(nil)
    0
    """
    if is_nil(s):
        return 0
    return 1 + length(rest(s))


def total(s):
    """Return the sum of the numbers of the linked list s.

    >>> total(llist(3, 1, 4))
    8
    >>> total(nil)
    0
    """
    if is_nil(s):
        return 0
    return first(s) + total(rest(s))


def item(s, k):
    """Return the item at position k of the linked list s.

    The first item has position 0.

    >>> item(llist(3, 1, 4), 0)
    3
    >>> item(llist(3, 1, 4), 2)
    4
    """
    if k == 0:
        return first(s)
    return item(rest(s), k - 1)


def last(s):
    """Return the last item of the linked list s, which is not empty.

    >>> last(llist(3, 1, 4))
    4
    """
    if is_nil(rest(s)):
        return first(s)
    return last(rest(s))


def index_of(s, x):
    """Return the position of the first item of s that equals x, or -1.

    A variation: the recursive call returns a position in the rest of the
    list, which is one less than the position in the list itself.

    >>> index_of(llist(3, 1, 4, 1), 1)
    1
    >>> index_of(llist(3, 1, 4, 1), 3)
    0
    >>> index_of(llist(3, 1, 4, 1), 9)
    -1
    """
    if is_nil(s):
        return -1
    if first(s) == x:
        return 0
    found = index_of(rest(s), x)
    if found == -1:
        return -1
    return found + 1


def length_iter(s):
    """Return the number of items of the linked list s, with a loop.

    The loop runs in one frame, so the list may be long.

    >>> length_iter(llist(3, 1, 4))
    3
    >>> length_iter(integers(1, 50000))
    50000
    """
    count = 0
    while not is_nil(s):
        count = count + 1
        s = rest(s)
    return count


# ---------------------------------------------------------------------------
# Functions that build a list
# ---------------------------------------------------------------------------

def integers(a, b):
    """Return the linked list of the integers from a to b, both included.

    The list is built from its last item to its first.

    >>> integers(3, 6)
    pair(3, pair(4, pair(5, pair(6, nil))))
    >>> integers(5, 4)
    nil
    """
    result = nil
    while b >= a:
        result = pair(b, result)
        b = b - 1
    return result


def scale(s, k):
    """Return the linked list of the numbers of s, each multiplied by k.

    >>> scale(llist(1, 2, 3), 10)
    pair(10, pair(20, pair(30, nil)))
    """
    if is_nil(s):
        return nil
    return pair(first(s) * k, scale(rest(s), k))


def append(s, t):
    """Return the linked list of the items of s, followed by the items of t.

    >>> append(llist(1, 2), llist(3, 4))
    pair(1, pair(2, pair(3, pair(4, nil))))
    >>> append(nil, llist(3, 4))
    pair(3, pair(4, nil))
    """
    if is_nil(s):
        return t
    return pair(first(s), append(rest(s), t))


def reverse(s):
    """Return the linked list of the items of s in the opposite order.

    >>> reverse(llist(1, 2, 3))
    pair(3, pair(2, pair(1, nil)))
    >>> reverse(nil)
    nil
    """
    result = nil
    while not is_nil(s):
        result = pair(first(s), result)
        s = rest(s)
    return result


def take(s, k):
    """Return the linked list of the first k items of s.

    A variation with two base cases: enough items were taken, or the list
    has ended. The result is made of k new pairs.

    >>> take(llist(3, 1, 4, 1, 5), 2)
    pair(3, pair(1, nil))
    >>> take(llist(3, 1), 5)
    pair(3, pair(1, nil))
    >>> take(llist(3, 1), 0)
    nil
    """
    if k == 0 or is_nil(s):
        return nil
    return pair(first(s), take(rest(s), k - 1))


def drop(s, k):
    """Return the linked list s without its first k items.

    A variation that builds nothing: the result is a part of s itself.

    >>> drop(llist(3, 1, 4, 1, 5), 2)
    pair(4, pair(1, pair(5, nil)))
    >>> drop(llist(3, 1), 5)
    nil
    """
    if k == 0 or is_nil(s):
        return s
    return drop(rest(s), k - 1)


s = llist(3, 1, 4, 1, 5)

print("A linked list")
print("  as pairs:        ", s)
print("  in Lisp notation:", show(s))
print("  its length:", length(s), "  its sum:", total(s))
print("  item 0:", item(s, 0), "  item 2:", item(s, 2), "  the last item:", last(s))
print("  the position of 4:", index_of(s, 4), "  the position of 9:", index_of(s, 9))

print()
print("New lists from old ones")
print("  scale(s, 10):    ", show(scale(s, 10)))
print("  reverse(s):      ", show(reverse(s)))
print("  append(s, s):    ", show(append(s, s)))
print("  take(s, 2):      ", show(take(s, 2)))
print("  drop(s, 2):      ", show(drop(s, 2)))
print("  s is unchanged:  ", show(s))

print()
print("Lists of lists")
table = llist(llist(1, 2), llist(3, 4), llist(5, 6))
print("  the list:", show(table))
print("  its length:", length(table), "  its second item:", show(item(table, 1)))

print()
print("A long list needs a loop")
print("  length_iter(integers(1, 100000)) =", length_iter(integers(1, 100000)))
