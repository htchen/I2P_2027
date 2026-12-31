# Week 11 Practice - Problem 8 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p08_a_stack_that_knows_its_minimum.py

"""
# A Stack That Knows Its Minimum

The class `Stack` below is a pile of items. `push` puts an item on top,
`pop` takes the top item off and returns it, `top` returns the top item
and leaves it there, and `size` returns the number of items.

Write the class `MinStack`, a kind of `Stack` for items that can be
compared with `<`. It has one more method.

- `stack.minimum()` returns the smallest item that is on the stack now.
  The item stays where it is.

`minimum` must not look through the items: `minimum`, `push`, and `pop`
must each take a number of steps that does not depend on how many items
the stack holds. So a `MinStack` has to remember more than a `Stack`
does, and it has to keep that up to date when an item is pushed or
popped. One way is a second list that holds, for every height of the
stack, the smallest item up to that height.

Rules:

- `MinStack` inherits from `Stack`, and it does not define `top` and
  `size` again.
- The `push` and the `pop` of `MinStack` call the `push` and the `pop` of
  `Stack` to do the work on the items, and add what a `MinStack` needs.
- Do not change `Stack`.

`minimum`, `pop`, and `top` are never called on an empty stack.
"""


class Stack:
    """A pile of items: the item that was pushed last is popped first."""

    def __init__(self):
        self.items = []

    def push(self, item):
        """Put the item on top of the stack."""
        self.items.append(item)

    def pop(self):
        """Take the top item off the stack and return it."""
        return self.items.pop()

    def top(self):
        """Return the top item, which stays on the stack."""
        return self.items[-1]

    def size(self):
        """Return the number of items."""
        return len(self.items)


class MinStack(Stack):
    """A stack that tells its smallest item in one step.

    >>> stack = MinStack()
    >>> stack.push(5)
    >>> stack.push(3)
    >>> stack.push(7)
    >>> stack.minimum()
    3
    >>> stack.pop(), stack.pop()
    (7, 3)
    >>> stack.minimum()
    5
    >>> stack.top(), stack.size()
    (5, 1)
    >>> isinstance(stack, Stack)
    True
    """

    def __init__(self):
        "*** YOUR CODE HERE ***"

    def push(self, item):
        """Put the item on top of the stack."""
        "*** YOUR CODE HERE ***"

    def pop(self):
        """Take the top item off the stack and return it."""
        "*** YOUR CODE HERE ***"

    def minimum(self):
        """Return the smallest item on the stack."""
        "*** YOUR CODE HERE ***"
