# Week 11 Practice - Problem 9 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p09_reversing_a_linked_list_in_place.py

"""
# Reversing a Linked List in Place

The class `Link` below is the linked list of the lecture: a link has a
first item and the rest of the list, and the empty list is `Link.empty`.

Write `reverse_in_place(s)`. It reverses the linked list `s` by changing
the `rest` of its links, and it returns the reversed list: the link that
was the last one is the first one now. For the empty list it returns
`Link.empty`.

The function makes no new link, and it leaves the `first` of every link
as it is. After the call the same links hold the same items, and only
the order of the links has changed.

A list can have thousands of links. So the function uses a loop and no
recursion, and it does not put the links or the items into a Python
list: a few names are enough.

## Restrictions

- Do not use recursion; no function may call itself.
- Do not use a list, a tuple, a dictionary, or a set, nor a function that
  makes one: build the structure from objects of your own classes. An
  assignment to several names at once, such as `a, b = b, a`, is allowed.
"""


class Link:
    """A linked list: a first item and the rest of the list."""
    empty = ()

    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest

    def __repr__(self):
        if self.rest is Link.empty:
            return f"Link({repr(self.first)})"
        return f"Link({repr(self.first)}, {repr(self.rest)})"


def reverse_in_place(s):
    """Reverse the linked list s by changing its links. Return the new first link.

    >>> s = Link(1, Link(2, Link(3)))
    >>> last = s.rest.rest
    >>> t = reverse_in_place(s)
    >>> t
    Link(3, Link(2, Link(1)))
    >>> t is last
    True
    >>> s
    Link(1)
    >>> reverse_in_place(Link.empty) is Link.empty
    True
    """
    "*** YOUR CODE HERE ***"
