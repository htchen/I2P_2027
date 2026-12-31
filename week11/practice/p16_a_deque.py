# Week 11 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_a_deque.py

"""
# A Deque

A deque (say "deck": a double-ended queue) is a sequence that takes items
and gives them back at both of its ends. Write the class `Deque`.

- `Deque()` makes an empty deque.
- `d.is_empty()` returns `True` if the deque has no items.
- `d.insert_front(item)` and `d.insert_rear(item)` add an item at the
  front or at the rear.
- `d.delete_front()` and `d.delete_rear()` remove the item at the front
  or at the rear and return it.
- `d.front()` and `d.rear()` return the item at the front or at the rear,
  which stays in the deque.

Each of these operations must take a fixed number of steps, whatever the
number of items. The linked list of the queue of the lecture cannot do
that: to delete its last link, one needs the link before it. So in a
deque every node knows both of its neighbours.

```
          first                         last
            │                             │
  None ← [ 'a' ] ⇄ [ 'b' ] ⇄ [ 'c' ] ⇄ [ 'd' ] → None
```

The class `Node` below is one node. Its attribute `item` is an item of
the deque, `before` is the node next to it towards the front, and `after`
is the node next to it towards the rear. The node at the front has
`None` for `before`, and the node at the rear has `None` for `after`. A
deque has two attributes: `first`, the node at the front, and `last`, the
node at the rear. Both are `None` when the deque is empty.

The nodes are the whole representation: do not use a list, a tuple, a
dictionary, or a set. The four operations that need an item are never
called on an empty deque. Do not change `Node`.

## Restrictions

- Do not use a list, a tuple, a dictionary, or a set, nor a function that
  makes one: build the structure from objects of your own classes. An
  assignment to several names at once, such as `a, b = b, a`, is allowed.
- Do not import anything.
- Do not use recursion; no function may call itself.
"""


class Node:
    """One item of a deque, and the nodes next to it on both sides."""

    def __init__(self, item):
        self.item = item
        self.before = None
        self.after = None


class Deque:
    """A sequence that takes and gives items at both ends.

    >>> d = Deque()
    >>> d.insert_rear("b")
    >>> d.insert_rear("c")
    >>> d.insert_front("a")
    >>> d.front(), d.rear()
    ('a', 'c')
    >>> d.first.after.item, d.last.before.item
    ('b', 'b')
    >>> d.delete_rear(), d.delete_front()
    ('c', 'a')
    >>> d.first is d.last, d.first.before, d.first.after
    (True, None, None)
    >>> d.delete_front(), d.is_empty()
    ('b', True)
    """

    def __init__(self):
        "*** YOUR CODE HERE ***"

    def is_empty(self):
        """Return True if the deque has no items."""
        "*** YOUR CODE HERE ***"

    def front(self):
        """Return the item at the front."""
        "*** YOUR CODE HERE ***"

    def rear(self):
        """Return the item at the rear."""
        "*** YOUR CODE HERE ***"

    def insert_front(self, item):
        """Add the item at the front."""
        "*** YOUR CODE HERE ***"

    def insert_rear(self, item):
        """Add the item at the rear."""
        "*** YOUR CODE HERE ***"

    def delete_front(self):
        """Remove the item at the front and return it."""
        "*** YOUR CODE HERE ***"

    def delete_rear(self):
        """Remove the item at the rear and return it."""
        "*** YOUR CODE HERE ***"
