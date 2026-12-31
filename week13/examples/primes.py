"""Week 13 example: the prime numbers as a stream.

Two definitions of one stream. The sieve of Eratosthenes keeps the first
number, strikes out its multiples from the rest, and sieves what is left.
The second definition tests every number against the primes up to its
square root, which are items of the very stream that is being defined.

Run this file:    python3 primes.py

Before you run it: the sieve builds one filter for every prime that it
finds, and a number passes through all the filters before it. How many
remainders does the sieve compute to find the first 300 primes? How many
does the second definition need? The demonstration counts them.
"""

from sicp import stream, stream_first, stream_rest, empty_stream

divisions = [0]    # the number of remainders computed so far


def divides(d, n):
    """Return True if d divides n, and count the division.

    >>> divides(3, 12), divides(5, 12)
    (True, False)
    """
    divisions[0] = divisions[0] + 1
    return n % d == 0


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n."""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def stream_ref(s, n):
    """Return the item at position n of the stream s (the first has
    position 0)."""
    while n > 0:
        s = stream_rest(s)
        n = n - 1
    return stream_first(s)


def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ..."""
    return stream(n, lambda: integers_from(n + 1))


def stream_filter(keep, s):
    """Return the stream of the items x of the stream s for which keep(x)
    is true."""
    while s is not empty_stream and not keep(stream_first(s)):
        s = stream_rest(s)
    if s is empty_stream:
        return empty_stream
    return stream(stream_first(s), lambda: stream_filter(keep, stream_rest(s)))


def sieve(s):
    """Return the stream of the prime numbers, if s is the stream 2, 3, 4,
    ... Keep the first item of s, strike out its multiples from the rest of
    s, and sieve what is left.

    >>> take(sieve(integers_from(2)), 10)
    [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    """
    p = stream_first(s)
    return stream(p, lambda: sieve(stream_filter(lambda x: not divides(p, x),
                                                 stream_rest(s))))


def is_prime(n):
    """Return True if no item p of the stream primes with p * p <= n
    divides n.

    >>> [n for n in range(2, 30) if is_prime(n)]
    [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    """
    s = primes
    while stream_first(s) ** 2 <= n:
        if divides(stream_first(s), n):
            return False
        s = stream_rest(s)
    return True


primes = stream(2, lambda: stream_filter(is_prime, integers_from(3)))


def twins(s):
    """Return the stream of the tuples (p, q) of neighbours in the stream s
    with q - p == 2.

    >>> take(twins(primes), 5)
    [(3, 5), (5, 7), (11, 13), (17, 19), (29, 31)]
    """
    p = stream_first(s)
    while stream_first(stream_rest(s)) - p != 2:
        s = stream_rest(s)
        p = stream_first(s)
    q = stream_first(stream_rest(s))
    return stream((p, q), lambda: twins(stream_rest(s)))


def first_gap(s, size):
    """Return the first tuple (p, q) of neighbours in the stream s with
    q - p >= size.

    >>> first_gap(primes, 6)
    (23, 29)
    """
    while stream_first(stream_rest(s)) - stream_first(s) < size:
        s = stream_rest(s)
    return stream_first(s), stream_first(stream_rest(s))


def first_above(s, bound):
    """Return the first item of the stream s that is greater than bound.

    >>> first_above(primes, 100)
    101
    """
    while stream_first(s) <= bound:
        s = stream_rest(s)
    return stream_first(s)


print("The sieve of Eratosthenes")
sieved = sieve(integers_from(2))
print("  the first 15 primes:", take(sieved, 15))
divisions[0] = 0
print("  the 300th prime:", stream_ref(sieve(integers_from(2)), 299))
print("  remainders that the sieve computed for 300 primes:", divisions[0])

print()
print("The primes, defined by themselves")
print("  the first 15 primes:", take(primes, 15))
divisions[0] = 0
print("  the 300th prime:", stream_ref(primes, 299))
print("  remainders that this definition computed for 300 primes:", divisions[0])
divisions[0] = 0
again = stream_ref(primes, 299)
print("  asked again:", again, "| remainders computed this time:", divisions[0])
print("  the 5000th prime:", stream_ref(primes, 4999))
print("  (the sieve cannot go that far: each of its filters is a call")
print("  inside the call of the next, and Python stops near 500 filters)")

print()
print("Streams made from the primes")
print("  twin primes:", take(twins(primes), 8))
print("  the first prime above 10000:", first_above(primes, 10000))
print("  the first two neighbours that are 20 or more apart:", first_gap(primes, 20))
print("  and 50 or more apart:", first_gap(primes, 50))
