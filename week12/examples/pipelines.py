"""Week 12 example: pipelines of generators.

A generator can take its items from another generator. A row of such
generators is a pipeline: enumerate, filter, map, accumulate, as in
Week 7, but one item at a time passes through all the stages, and no
stage ever holds a list.

Run this file:    python3 pipelines.py

Before you run it: the file sends the numbers 1, 2, 3 through two stages
that print what passes through them, "in" and "out". In which order do
the six lines appear?
"""

END = ["the end"]    # one object that is an item of no series


def take(n, iterable):
    """Return a list of the first n items of an iterable (of all, if it has fewer).

    >>> take(3, "generator")
    ['g', 'e', 'n']
    """
    it = iter(iterable)
    result = []
    while len(result) < n:
        x = next(it, END)
        if x is END:
            return result
        result.append(x)
    return result


def naturals():
    """Yield 0, 1, 2, ... without end.

    >>> take(4, naturals())
    [0, 1, 2, 3]
    """
    k = 0
    while True:
        yield k
        k = k + 1


def apply_to_each(f, iterable):
    """Yield f(x) for every item x of the iterable. This is map.

    >>> list(apply_to_each(abs, [3, -4, 5]))
    [3, 4, 5]
    >>> take(4, apply_to_each(lambda x: x * x, naturals()))
    [0, 1, 4, 9]
    """
    for x in iterable:
        yield f(x)


def keep_if(test, iterable):
    """Yield the items of the iterable for which test is true. This is filter.

    >>> list(keep_if(lambda x: x % 2 == 1, range(10)))
    [1, 3, 5, 7, 9]
    """
    for x in iterable:
        if test(x):
            yield x


def loud(label, iterable):
    """Yield the items of the iterable, and print each one with a label.

    >>> list(loud("item", [7, 8]))
      item 7
      item 8
    [7, 8]
    """
    for x in iterable:
        print(" ", label, x)
        yield x


def totals(iterable):
    """Yield the running totals of the numbers of an iterable.

    >>> list(totals([3, 1, 4, 1, 5]))
    [3, 4, 8, 9, 14]
    >>> take(6, totals(naturals()))
    [0, 1, 3, 6, 10, 15]
    """
    total = 0
    for x in iterable:
        total = total + x
        yield total


def skip(n, iterable):
    """Yield the items of the iterable that come after the first n.

    >>> list(skip(2, "generator"))
    ['n', 'e', 'r', 'a', 't', 'o', 'r']
    >>> take(3, skip(10, naturals()))
    [10, 11, 12]
    """
    it = iter(iterable)
    for _ in range(n):
        next(it, END)
    for x in it:
        yield x


def numbered(iterable, start):
    """Yield (start, first item), (start + 1, second item), ... This is enumerate.

    >>> list(numbered("abc", 1))
    [(1, 'a'), (2, 'b'), (3, 'c')]
    """
    k = start
    for x in iterable:
        yield k, x
        k = k + 1


def factorials():
    """Yield 1, 1, 2, 6, 24, ...: the factorials of 0, 1, 2, ... without end.

    >>> take(6, factorials())
    [1, 1, 2, 6, 24, 120]
    """
    product = 1
    for k in naturals():
        yield product
        product = product * (k + 1)


print("Three generators in a row")
odd = keep_if(lambda x: x % 2 == 1, naturals())
squares = apply_to_each(lambda x: x * x, odd)
print("  the squares of the first five odd numbers:", take(5, squares))
print("  asked again, the pipeline goes on:", take(3, squares))

print()
print("One item at a time passes through all the stages")
pipe = loud("out", apply_to_each(lambda x: 10 * x, loud("in", [1, 2, 3])))
print("  the result:", list(pipe))

print()
print("A stage that keeps something between its items")
print("  running totals of 3, 1, 4, 1, 5:", list(totals([3, 1, 4, 1, 5])))
print("  the sums of the first odd numbers:",
      take(8, totals(keep_if(lambda x: x % 2 == 1, naturals()))))

print()
print("Generator expressions")
print("  a list comprehension:", [x * x for x in range(6)])
lazy = (x * x for x in naturals() if x % 2 == 1)
print("  a generator expression, the first five items:", take(5, lazy))
print("  the sum of the squares of 1 to 10:", sum(x * x for x in range(1, 11)))
print("  the longest word:", max(len(word) for word in ["to", "be", "or", "not"]))

print()
print("A series of better and better approximations")
approximations = totals(1 / f for f in factorials())
for k, value in numbered(take(12, approximations), 0):
    if k % 2 == 1:
        print(f"  the sum of 1/k! up to k = {k:2d}: {value:.10f}")
print("  the sums come closer and closer to e = 2.7182818284...")

print()
print("The beginning is skipped, and the rest is not computed")
print("  the odd numbers at the positions 1000 to 1004:",
      take(5, skip(1000, keep_if(lambda x: x % 2 == 1, naturals()))))
