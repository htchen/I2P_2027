"""Week 11 example: a queue, and two programs that use it.

A queue gives its items back in the order in which they came. The class
keeps two names into one linked list: front, where items leave, and rear,
where items arrive. Each operation takes a fixed number of steps.

Run this file:    python3 queues.py

Before you run it: five children stand in a circle and pass a potato
round. Whoever holds it after three passes leaves the circle, and the
next child starts again. With the children Ann, Bo, Cy, Di, and Ed, in
this order, who is the last one in the circle?
"""


class Link:
    """A linked list: a first item and the rest of the list."""
    empty = ()
    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest


class Queue:
    """A queue: items leave in the order in which they came.

    >>> q = Queue()
    >>> q.enqueue("a")
    >>> q.enqueue("b")
    >>> q.dequeue()
    'a'
    >>> q.enqueue("c")
    >>> q.size(), q.items()
    (2, ['b', 'c'])
    >>> q.dequeue(), q.dequeue(), q.is_empty()
    ('b', 'c', True)
    """
    def __init__(self):
        self.front = Link.empty
        self.rear = Link.empty
        self.count = 0
    def is_empty(self):
        return self.front is Link.empty
    def size(self):
        return self.count
    def enqueue(self, item):
        """Add the item at the rear."""
        link = Link(item)
        if self.is_empty():
            self.front = link
        else:
            self.rear.rest = link
        self.rear = link
        self.count = self.count + 1
    def dequeue(self):
        """Remove the item at the front and return it."""
        item = self.front.first
        self.front = self.front.rest
        self.count = self.count - 1
        return item
    def items(self):
        """Return a Python list of the items, from the front to the rear."""
        found, link = [], self.front
        while link is not Link.empty:
            found.append(link.first)
            link = link.rest
        return found


def hot_potato(names, passes):
    """Return the order in which the players leave the circle. The potato
    starts with the first player. Whoever holds it after the given number
    of passes leaves, and the next player starts again.

    >>> hot_potato(["Ann", "Bo", "Cy"], 1)
    ['Bo', 'Ann', 'Cy']
    >>> hot_potato(["Ann", "Bo", "Cy"], 0)
    ['Ann', 'Bo', 'Cy']
    """
    circle = Queue()
    for name in names:
        circle.enqueue(name)
    out = []
    while not circle.is_empty():
        for _ in range(passes):
            circle.enqueue(circle.dequeue())
        out.append(circle.dequeue())
    return out


def round_robin(jobs, turn):
    """Return the names of the jobs in the order in which they finish.
    jobs is a list of pairs (name, minutes of work). The jobs wait in a
    queue. The job at the front works for at most turn minutes; if it is
    not finished then, it goes to the rear with the work that remains.

    A variation: the items of the queue are pairs, and an item that is
    taken out may be put back in a changed form.

    >>> round_robin([("a", 5), ("b", 2), ("c", 4)], 2)
    ['b', 'c', 'a']
    >>> round_robin([("a", 5), ("b", 2), ("c", 4)], 10)
    ['a', 'b', 'c']
    """
    waiting = Queue()
    for job in jobs:
        waiting.enqueue(job)
    finished = []
    while not waiting.is_empty():
        name, minutes = waiting.dequeue()
        if minutes <= turn:
            finished.append(name)
        else:
            waiting.enqueue((name, minutes - turn))
    return finished


print("A queue")
q = Queue()
for item in ["a", "b", "c"]:
    q.enqueue(item)
print("  after three items:", q.items(), "  size:", q.size())
print("  dequeue twice:", q.dequeue(), q.dequeue(), "  what remains:", q.items())
q.enqueue("d")
print("  front and rear after one more item:", q.front.first, q.rear.first)
print("  dequeue twice:", q.dequeue(), q.dequeue(), "  is_empty:", q.is_empty())
q.enqueue("e")
print("  the queue was empty and is used again:", q.items())

print()
print("The hot potato")
children = ["Ann", "Bo", "Cy", "Di", "Ed"]
order = hot_potato(children, 3)
print("  they leave in this order:", order)
print("  the last one in the circle:", order[-1])

print()
print("Jobs that take turns")
jobs = [("report", 7), ("mail", 2), ("backup", 4), ("print", 1)]
for turn in (1, 3, 10):
    print(f"  turns of {turn:2d} minutes:", round_robin(jobs, turn))
