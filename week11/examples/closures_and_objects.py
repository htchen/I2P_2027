"""Week 11 example: the same objects as closures and as classes.

A function with local state and an instance of a class are two forms of
one idea: some state, and operations that reach it. Each program below is
written twice, so that the two forms can be read side by side.

Run this file:    python3 closures_and_objects.py

Before you run it: mean is make_averager() and avg is Averager(). After
the numbers 10, 20, and 60 have gone into both, which of the two can tell
how many numbers it has seen, and how is it asked?
"""


def make_averager():
    """Return a function that takes a number and returns the average of all
    the numbers that it has taken so far.

    >>> mean = make_averager()
    >>> mean(10), mean(20), mean(60)
    (10.0, 15.0, 30.0)
    """
    total, count = 0, 0
    def add(x):
        nonlocal total, count
        total, count = total + x, count + 1
        return total / count
    return add


class Averager:
    """The same as a class: add takes a number and returns the average of
    all the numbers so far.

    >>> avg = Averager()
    >>> avg.add(10), avg.add(20), avg.add(60)
    (10.0, 15.0, 30.0)
    >>> avg.count, avg.total
    (3, 90)
    """
    def __init__(self):
        self.total = 0
        self.count = 0
    def add(self, x):
        self.total = self.total + x
        self.count = self.count + 1
        return self.total / self.count


def make_adder(n):
    """Return a function that adds n to its argument.

    >>> add_three = make_adder(3)
    >>> add_three(4), make_adder(10)(1)
    (7, 11)
    """
    def adder(x):
        return x + n
    return adder


class Adder:
    """The same as a class whose instances can be called. The method
    __call__ runs when an instance is used as a function.

    >>> add_three = Adder(3)
    >>> add_three(4), Adder(10)(1)
    (7, 11)
    >>> add_three.n
    3
    """
    def __init__(self, n):
        self.n = n
    def __call__(self, x):
        return x + self.n


def make_history(limit):
    """Return two functions over one list: record(item) remembers the item,
    and recent() returns a list of the last limit items, the oldest first.

    A variation: two operations on one state. As closures they are two
    functions that have to be handed out together.

    >>> record, recent = make_history(2)
    >>> record("a"), record("b"), record("c")
    (None, None, None)
    >>> recent()
    ['b', 'c']
    """
    items = []
    def record(item):
        items.append(item)
        if len(items) > limit:
            items.pop(0)
    def recent():
        return items[:]
    return record, recent


class History:
    """The same as a class: one object, and the operations are its methods.

    >>> h = History(2)
    >>> h.record("a"), h.record("b"), h.record("c")
    (None, None, None)
    >>> h.recent()
    ['b', 'c']
    """
    def __init__(self, limit):
        self.limit = limit
        self.items = []
    def record(self, item):
        self.items.append(item)
        if len(self.items) > self.limit:
            self.items.pop(0)
    def recent(self):
        return self.items[:]


print("A running average, twice")
mean = make_averager()
avg = Averager()
for x in [10, 20, 60]:
    print(f"  after {x}: the closure says {mean(x)}, the instance says {avg.add(x)}")
print("  the instance shows its state:", avg.count, "numbers with the total", avg.total)
print("  the closure keeps its state in a frame that no name outside can reach")

print()
print("An adder, twice")
print("  as functions:", [f(100) for f in [make_adder(1), make_adder(2)]])
print("  as objects:  ", [f(100) for f in [Adder(1), Adder(2)]])
print("  map takes either:", list(map(make_adder(5), [1, 2, 3])),
      list(map(Adder(5), [1, 2, 3])))

print()
print("A history, twice")
record, recent = make_history(3)
h = History(3)
for word in ["to", "be", "or", "not", "to", "be"]:
    record(word)
    h.record(word)
print("  closures:", recent(), "  instance:", h.recent())
h.limit = 4
h.record("that")
h.record("is")
print("  after h.limit = 4 and two more words:", h.recent())
print("  an attribute can be changed later; the closures offer no way to do that")

print()
print("Every object has a state of its own, in both forms")
m1, m2 = make_averager(), make_averager()
a1, a2 = Averager(), Averager()
print("  closures: ", m1(4), m2(8), m1(6))
print("  instances:", a1.add(4), a2.add(8), a1.add(6))
