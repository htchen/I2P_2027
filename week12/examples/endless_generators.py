"""Week 12 example: generators without end.

A generator computes an item when it is asked, so its series need not
end. The generator describes the whole series, and the user decides how
much of it to take: the first ten items, or the first item with some
property.

Run this file:    python3 endless_generators.py

Before you run it: what is the first Fibonacci number with more than
twenty digits? You do not know how far to go, so a function fib(n) with
a fixed n does not help. Read how the file finds it.
"""

END = ["the end"]    # one object that is an item of no series


def take(n, iterable):
    """Return a list of the first n items of an iterable.

    If the iterable has fewer than n items, return all of them.

    >>> take(3, "generator")
    ['g', 'e', 'n']
    >>> take(10, [1, 2])
    [1, 2]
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

    >>> take(5, naturals())
    [0, 1, 2, 3, 4]
    """
    k = 0
    while True:
        yield k
        k = k + 1


def fibs():
    """Yield the Fibonacci numbers 0, 1, 1, 2, 3, 5, ... without end.

    >>> take(12, fibs())
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
    """
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def is_prime(n):
    """Return True if the integer n is a prime number.

    >>> is_prime(97), is_prime(91), is_prime(1)
    (True, False, False)
    """
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d = d + 1
    return True


def primes():
    """Yield the prime numbers 2, 3, 5, 7, ... without end.

    >>> take(10, primes())
    [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    """
    for n in naturals():
        if is_prime(n):
            yield n


def powers_of(b):
    """Yield 1, b, b ** 2, b ** 3, ... without end.

    >>> take(8, powers_of(2))
    [1, 2, 4, 8, 16, 32, 64, 128]
    """
    power = 1
    while True:
        yield power
        power = power * b


def triangles():
    """Yield the triangle numbers 1, 3, 6, 10, ... without end.

    The triangle number at position k is 1 + 2 + ... + k.

    >>> take(6, triangles())
    [1, 3, 6, 10, 15, 21]
    """
    total, k = 0, 1
    while True:
        total = total + k
        yield total
        k = k + 1


def first_above(limit, numbers):
    """Return the first number of a series that is above limit, or None.

    >>> first_above(1000, fibs())
    1597
    >>> first_above(50, powers_of(3))
    81
    >>> print(first_above(50, [10, 20, 30]))
    None
    """
    for x in numbers:
        if x > limit:
            return x
    return None


def twin_primes():
    """Yield the pairs of primes that differ by 2: (3, 5), (5, 7), (11, 13), ...

    Nobody knows whether this series has an end.

    >>> take(5, twin_primes())
    [(3, 5), (5, 7), (11, 13), (17, 19), (29, 31)]
    """
    before = 2
    for p in primes():
        if p - before == 2:
            yield before, p
        before = p


print("The beginning of a series without end")
print("  naturals:", take(8, naturals()))
print("  fibs:", take(12, fibs()))
print("  primes:", take(12, primes()))
print("  powers of 2:", take(11, powers_of(2)))
print("  triangle numbers:", take(8, triangles()))

print()
print("Each generator has a place of its own")
n = naturals()
m = naturals()
print("  next(n) three times:", next(n), next(n), next(n), "  next(m) once:", next(m))

print()
print("The first item with a property")
print("  the first Fibonacci number above 1000:", first_above(1000, fibs()))
print("  the first Fibonacci number with more than twenty digits:",
      first_above(10 ** 20, fibs()))
print("  the first prime above a million:", first_above(10 ** 6, primes()))
print("  the first power of 2 above a million:", first_above(10 ** 6, powers_of(2)))
for t in triangles():
    if t % 1000 == 0:
        break
print("  the first triangle number that ends in 000:", t)

print()
print("One generator takes its items from another")
print("  twin primes:", take(8, twin_primes()))
print("  is there a Fibonacci number above 1000 that is even?",
      any(f > 1000 and f % 2 == 0 for f in fibs()))
