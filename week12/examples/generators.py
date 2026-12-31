"""Week 12 example: generator functions.

A function with yield in its body is a generator function. A call of it
runs nothing and returns a generator. Each next runs the body to the next
yield, and there the frame waits, with its names and its place.

Run this file:    python3 generators.py

Before you run it: read chatty below. Which lines does the file print
between "calling chatty()" and "the first next"? And how many lines are
printed in all when the generator is asked three times?
"""


def countdown(n):
    """Yield n, n - 1, ..., 1.

    >>> list(countdown(4))
    [4, 3, 2, 1]
    >>> c = countdown(2)
    >>> next(c), next(c), next(c, "lift-off")
    (2, 1, 'lift-off')
    """
    while n > 0:
        yield n
        n = n - 1


def chatty():
    """Yield 1 and 2, and print what happens in between.

    >>> g = chatty()
    >>> next(g)
      (started)
    1
    >>> next(g)
      (between)
    2
    >>> next(g, "nothing left")
      (finished)
    'nothing left'
    """
    print("  (started)")
    yield 1
    print("  (between)")
    yield 2
    print("  (finished)")


def divisors_list(n):
    """Return the list of the positive integers that divide n.

    >>> divisors_list(12)
    [1, 2, 3, 4, 6, 12]
    """
    result = []
    for d in range(1, n + 1):
        if n % d == 0:
            result.append(d)
    return result


def divisors(n):
    """Yield the positive integers that divide n, in increasing order.

    >>> list(divisors(12))
    [1, 2, 3, 4, 6, 12]
    >>> big = divisors(10 ** 12)
    >>> next(big), next(big), next(big)
    (1, 2, 4)
    """
    for d in range(1, n + 1):
        if n % d == 0:
            yield d


def digits(n):
    """Yield the digits of the integer n >= 0, the last digit first.

    >>> list(digits(2027))
    [7, 2, 0, 2]
    >>> list(digits(0))
    [0]
    """
    if n == 0:
        yield 0
        return
    while n > 0:
        yield n % 10
        n = n // 10


def halves(n):
    """Yield n, n // 2, n // 4, ..., down to 1.

    >>> list(halves(20))
    [20, 10, 5, 2, 1]
    """
    while n >= 1:
        yield n
        n = n // 2


def hailstones(n):
    """Yield n and the numbers that follow it in the 3n + 1 series, down to 1.

    An even number is followed by its half, an odd number n by 3 * n + 1.

    >>> list(hailstones(6))
    [6, 3, 10, 5, 16, 8, 4, 2, 1]
    >>> max(hailstones(27)), len(list(hailstones(27)))
    (9232, 112)
    """
    while n != 1:
        yield n
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
    yield 1


def positions(target, items):
    """Yield every index at which target occurs in the sequence items.

    >>> list(positions("a", "banana"))
    [1, 3, 5]
    >>> next(positions(9, [3, 1, 4]), "not there")
    'not there'
    """
    for k, item in enumerate(items):
        if item == target:
            yield k


print("A generator runs when it is asked")
print("  calling chatty()")
g = chatty()
print("  the first next")
print("  ->", next(g))
print("  the second next")
print("  ->", next(g))
print("  the third next, with a second argument")
print("  ->", next(g, "nothing left"))

print()
print("Two generators of one function have two frames")
c = countdown(2)
d = countdown(9)
print("  next(c), next(d), next(c):", next(c), next(d), next(c))
print("  next(d), next(c, 'done'):", next(d), next(c, "done"))

print()
print("A generator is an iterator")
print("  list(countdown(5)):", list(countdown(5)))
print("  sum(countdown(100)):", sum(countdown(100)))
print("  3 in countdown(5):", 3 in countdown(5),
      "  7 in countdown(5):", 7 in countdown(5))
total = 0
for k in countdown(4):
    total = total + k * k
print("  the sum of the squares of 4, 3, 2, 1:", total)

print()
print("A list now, or one item at a time")
print("  divisors_list(360):", divisors_list(360))
big = divisors(10 ** 12)
print("  the first five divisors of 10 ** 12:", [next(big) for _ in range(5)])
print("  the digits of 2027, the last one first:", list(digits(2027)))
print("  hailstones(6):", list(hailstones(6)))
print("  the largest number on the way from 27 to 1:", max(hailstones(27)))

print()
print("Used once")
d = divisors(12)
print("  sum(d), then sum(d) again:", sum(d), sum(d))
print("  a new generator for a second walk:", sum(divisors(12)))
