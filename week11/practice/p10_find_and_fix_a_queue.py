# Week 11 Practice - Problem 10 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_a_queue.py

"""
# Find and Fix: a Queue

The class `Queue` is supposed to be the queue of the lecture. The
attribute `front` is the first link of a linked list with the items of
the queue, in the order in which they came, and `rear` is the last link
of that list. `enqueue` adds an item at the rear, and `dequeue` removes
the item at the front and returns it.

```python
class Queue:
    def __init__(self):
        self.front = Link.empty
        self.rear = Link.empty

    def is_empty(self):
        return self.front is Link.empty

    def enqueue(self, item):
        link = Link(item)
        if self.rear is Link.empty:
            self.front = link
        else:
            self.rear.rest = link
        self.rear = link

    def dequeue(self):
        item = self.front.first
        self.front = self.front.rest
        return item
```

For many series of operations the class does what it should. For others
it loses an item. Do two things.

1. Bind the name `counterexample` to a list of at most 6 steps for which
   this class goes wrong. A step is an integer, which is enqueued, or the
   string `"dequeue"`. The steps are carried out on a new queue, and they
   must never dequeue from a queue that has no items at that moment. The
   class goes wrong if a `dequeue` returns another item than it should or
   stops with an error, or if `is_empty()` gives the wrong answer after
   the last step.
2. Correct the class `FixedQueue` below, which has the same mistake, so
   that it works for every series of operations. Keep the representation:
   `front` is the first link and, as long as the queue has items, `rear`
   is the last link. `enqueue` and `dequeue` must each take a fixed
   number of steps, whatever the length of the queue.

Do not change `Link`. The hidden tests never dequeue from an empty queue.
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


counterexample = [1, 2, "dequeue", 3, "dequeue", "dequeue"]


class FixedQueue:
    """A queue: items leave in the order in which they came.

    >>> q = FixedQueue()
    >>> q.enqueue("a")
    >>> q.dequeue()
    'a'
    >>> q.enqueue("b")
    >>> q.enqueue("c")
    >>> q.is_empty()
    False
    >>> q.front
    Link('b', Link('c'))
    >>> q.dequeue(), q.dequeue()
    ('b', 'c')
    >>> q.is_empty()
    True
    """

    def __init__(self):
        self.front = Link.empty
        self.rear = Link.empty

    def is_empty(self):
        """Return True if the queue has no items."""
        return self.front is Link.empty

    def enqueue(self, item):
        """Add the item at the rear."""
        link = Link(item)
        if self.rear is Link.empty:
            self.front = link
        else:
            self.rear.rest = link
        self.rear = link

    def dequeue(self):
        """Remove the item at the front and return it."""
        item = self.front.first
        self.front = self.front.rest
        return item
