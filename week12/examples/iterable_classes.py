"""Week 12 example: classes that a for statement can walk over.

iter(x) calls the method x.__iter__(). A class whose method __iter__ is a
generator is an iterable: its objects can stand in a for statement, and
list, sum, max, the operator in, and the assignment to several names work
for them as well. Every walk gets a generator of its own.

Run this file:    python3 iterable_classes.py

Before you run it: g = countdown(3) is a generator and c = Countdown(3)
is an object of the class below. What are list(g), list(g) and
list(c), list(c)?
"""


class Link:
    """A linked list: a first item and the rest of the list.

    >>> s = Link(3, Link(1, Link(4)))
    >>> list(s), sum(s), max(s), 4 in s
    ([3, 1, 4], 8, 4, True)
    >>> [x * y for x in s for y in s if x < y]
    [12, 3, 4]
    """
    empty = ()
    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest
    def __repr__(self):
        if self.rest is Link.empty:
            return f"Link({repr(self.first)})"
        return f"Link({repr(self.first)}, {repr(self.rest)})"
    def __iter__(self):
        s = self
        while s is not Link.empty:
            yield s.first
            s = s.rest


def to_link(iterable):
    """Return a linked list with the items of an iterable, in the same order.

    >>> to_link("abc")
    Link('a', Link('b', Link('c')))
    >>> to_link(x * x for x in range(1, 4))
    Link(1, Link(4, Link(9)))
    >>> to_link([])
    ()
    """
    items = list(iterable)
    result = Link.empty
    for item in items[::-1]:
        result = Link(item, result)
    return result


class Tree:
    """A tree: a label and a list of branches, which are trees.

    >>> t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
    >>> list(t)
    [1, 2, 4, 5, 3]
    >>> max(t), sum(t), 5 in t
    (5, 15, True)
    """
    def __init__(self, label, branches=()):
        self.label = label
        self.branches = list(branches)
    def is_leaf(self):
        return len(self.branches) == 0
    def __repr__(self):
        if self.is_leaf():
            return f"Tree({repr(self.label)})"
        return f"Tree({repr(self.label)}, {repr(self.branches)})"
    def __iter__(self):
        yield self.label
        for b in self.branches:
            yield from b


def countdown(n):
    """Yield n, n - 1, ..., 1. The generator is an iterator: it is used once.

    >>> g = countdown(3)
    >>> list(g), list(g)
    ([3, 2, 1], [])
    """
    while n > 0:
        yield n
        n = n - 1


class Countdown:
    """The numbers start, start - 1, ..., 1, as an iterable.

    >>> c = Countdown(3)
    >>> list(c), list(c)
    ([3, 2, 1], [3, 2, 1])
    >>> [(a, b) for a in c for b in c if a < b]
    [(2, 3), (1, 3), (1, 2)]
    """
    def __init__(self, start):
        self.start = start
    def __iter__(self):
        n = self.start
        while n > 0:
            yield n
            n = n - 1


class Span:
    """The numbers start, start + step, ... that are below stop: our own range.

    >>> list(Span(0, 10, 3))
    [0, 3, 6, 9]
    >>> list(Span(0.5, 2, 0.5))
    [0.5, 1.0, 1.5]
    >>> span = Span(1, 4, 1)
    >>> sum(span), max(span), 3 in span, 4 in span
    (6, 3, True, False)
    """
    def __init__(self, start, stop, step):
        self.start = start
        self.stop = stop
        self.step = step
    def __repr__(self):
        return f"Span({self.start}, {self.stop}, {self.step})"
    def __iter__(self):
        x = self.start
        while x < self.stop:
            yield x
            x = x + self.step


class Grid:
    """A table of values with rows and columns. A walk goes row by row.

    >>> g = Grid([[1, 2, 3], [4, 5, 6]])
    >>> list(g)
    [1, 2, 3, 4, 5, 6]
    >>> list(g.column(1)), max(g), sum(g)
    ([2, 5], 6, 21)
    """
    def __init__(self, rows):
        self.rows = rows
    def __iter__(self):
        for row in self.rows:
            yield from row
    def column(self, k):
        """Yield the values of column k, from the top down."""
        for row in self.rows:
            yield row[k]


print("A linked list in a for statement")
s = Link(3, Link(1, Link(4)))
print("  the list:", s)
for x in s:
    print("  an item:", x)
print("  list, sum, max, in:", list(s), sum(s), max(s), 4 in s)
a, b, c = s
print("  three names for three items:", a, b, c)
print("  two loops over one list:", [x * y for x in s for y in s if x < y])
print("  to_link of a generator expression:", to_link(x * x for x in s))

print()
print("The two messages under their real names")
it = s.__iter__()
print("  it.__next__() twice:", it.__next__(), it.__next__(), "  next(it):", next(it))
print("  iter(it) is it:", iter(it) is it)

print()
print("A tree in a for statement")
t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
print("  the tree:", t)
print("  its labels:", list(t), "  the even ones:", [x for x in t if x % 2 == 0])
print("  max, sum, 5 in t:", max(t), sum(t), 5 in t)

print()
print("An iterator is used once, an iterable many times")
g = countdown(3)
print("  the generator countdown(3), twice:", list(g), list(g))
c = Countdown(3)
print("  the object Countdown(3), twice:", list(c), list(c))
print("  pairs from two walks at once:", [(a, b) for a in c for b in c if a < b])

print()
print("Our own range, and a table")
print("  Span(0, 10, 3):", list(Span(0, 10, 3)))
print("  Span(0.5, 2, 0.5):", list(Span(0.5, 2, 0.5)))
g = Grid([[1, 2, 3], [4, 5, 6]])
print("  the values of a grid:", list(g), "  its column 1:", list(g.column(1)))
print("  the largest value and the sum:", max(g), sum(g))
