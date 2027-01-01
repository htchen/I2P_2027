# Week 11 Practice - Problem 12 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p12_a_cycle_in_a_linked_list.py

"""
# A Cycle in a Linked List

With an assignment to `rest`, a linked list can be made to run into
itself: the `rest` of its last link is one of its own links, and a walk
along the list never ends. Such a list has a cycle.

```
s:  1 → 2 → 3 → 4 → 5
            ↑       │        a cycle of 3 links
            └───────┘
```

Write two functions.

- `has_cycle(s)` returns `True` if the linked list `s` has a cycle, and
  `False` if a walk along `s` comes to `Link.empty`.
- `cycle_length(s)` returns the number of links in the cycle of `s`, and
  0 if `s` has no cycle.

Both functions work with a fixed amount of memory: a few names, and no
list, set, or dictionary of the links that were seen. They do not change
the list: not the links, and not the items, which can be anything and
which can be equal to one another. A list can have many thousands of
links, so the functions use loops and no recursion, and the number of
steps must grow no faster than the number of links: a few thousand steps
for a list of 1000 links, and not a million.

A hint: let two names walk along the list, one of them twice as fast as
the other.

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


def has_cycle(s):
    """Return True if the linked list s has a cycle.

    >>> s = Link(1, Link(2, Link(3, Link(4, Link(5)))))
    >>> has_cycle(s)
    False
    >>> s.rest.rest.rest.rest.rest = s.rest.rest
    >>> has_cycle(s)
    True
    >>> has_cycle(Link.empty)
    False
    """
    "*** YOUR CODE HERE ***"


def cycle_length(s):
    """Return the number of links in the cycle of s, or 0 if s has no cycle.

    >>> s = Link(1, Link(2, Link(3, Link(4, Link(5)))))
    >>> cycle_length(s)
    0
    >>> s.rest.rest.rest.rest.rest = s.rest.rest
    >>> cycle_length(s)
    3
    >>> one = Link("a")
    >>> one.rest = one
    >>> cycle_length(one)
    1
    """
    "*** YOUR CODE HERE ***"
