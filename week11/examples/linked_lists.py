"""Week 11 example: linked lists made of objects that can change.

A Link is an object with two attributes, first and rest. Both can be
assigned to, so a list can be changed in place: an item replaced, a link
hung in, a link taken out. Two lists that share links change together.

Run this file:    python3 linked_lists.py

Before you run it: a and b below are two lists that share their last two
links. After the assignment b.rest.first = 30, what is a?
"""


class Link:
    """A linked list: a first item and the rest of the list.

    >>> s = Link(1, Link(2, Link(3)))
    >>> s
    Link(1, Link(2, Link(3)))
    >>> s.rest.first
    2
    >>> s.rest.rest.rest is Link.empty
    True
    """
    empty = ()
    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest
    def __repr__(self):
        if self.rest is Link.empty:
            return f"Link({repr(self.first)})"
        return f"Link({repr(self.first)}, {repr(self.rest)})"


def link_of(items):
    """Return a linked list of the items of a Python list.

    >>> link_of([1, 2, 3])
    Link(1, Link(2, Link(3)))
    >>> link_of([]) is Link.empty
    True
    """
    s = Link.empty
    for item in items[::-1]:
        s = Link(item, s)
    return s


def to_list(s):
    """Return a Python list of the items of the linked list s.

    >>> to_list(Link(1, Link(2, Link(3))))
    [1, 2, 3]
    """
    items = []
    while s is not Link.empty:
        items.append(s.first)
        s = s.rest
    return items


def map_in_place(f, s):
    """Replace every item x of the linked list s by f(x).

    >>> s = link_of([1, 2, 3])
    >>> map_in_place(lambda x: x * x, s)
    >>> s
    Link(1, Link(4, Link(9)))
    """
    while s is not Link.empty:
        s.first = f(s.first)
        s = s.rest


def insert_after(link, item):
    """Hang a new link with the item into the list, directly after link.

    >>> s = link_of([1, 2, 4])
    >>> insert_after(s.rest, 3)
    >>> s
    Link(1, Link(2, Link(3, Link(4))))
    """
    link.rest = Link(item, link.rest)


def remove_after(link):
    """Take the link after link out of the list. Return its item.

    >>> s = link_of([1, 2, 99, 3])
    >>> remove_after(s.rest)
    99
    >>> s
    Link(1, Link(2, Link(3)))
    """
    gone = link.rest
    link.rest = gone.rest
    return gone.first


def insert_sorted(s, item):
    """Put the item into the sorted linked list s, which stays sorted.
    Return the first link of the list: a new link, if the item is the
    smallest, and s itself otherwise.

    A variation: a change at the front needs a new first link, so the
    function returns the list and the caller writes s = insert_sorted(s, x).

    >>> s = link_of([2, 4, 6])
    >>> s = insert_sorted(s, 5)
    >>> s = insert_sorted(s, 1)
    >>> s = insert_sorted(s, 9)
    >>> s
    Link(1, Link(2, Link(4, Link(5, Link(6, Link(9))))))
    """
    if s is Link.empty or item < s.first:
        return Link(item, s)
    link = s
    while link.rest is not Link.empty and link.rest.first < item:
        link = link.rest
    insert_after(link, item)
    return s


print("A list of objects")
s = link_of([1, 2, 3])
print("  s:", s)
s.first = 10
s.rest.rest.first = 30
print("  after two assignments to first:", s)
map_in_place(lambda x: x + 1, s)
print("  after map_in_place:", s)

print()
print("Links hung in and taken out")
insert_after(s, 15)
print("  insert_after(s, 15):", s)
print("  remove_after(s.rest) returns", remove_after(s.rest), "and leaves", s)

print()
print("Two lists that share links")
tail = link_of([3, 4])
a = Link(1, tail)
b = Link(2, tail)
print("  a:", a, "  b:", b)
b.rest.first = 30
print("  after b.rest.first = 30")
print("  a:", a, "  b:", b)
print("  a.rest is b.rest:", a.rest is b.rest)
c = link_of(to_list(a))
print("  a copy is equal in its items and shares nothing:",
      to_list(c) == to_list(a), c.rest is a.rest)

print()
print("A list that stays sorted")
s = Link.empty
for x in [5, 2, 8, 1, 9, 3]:
    s = insert_sorted(s, x)
print("  after six insertions:", to_list(s))
