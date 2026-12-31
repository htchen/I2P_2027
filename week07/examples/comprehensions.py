"""Week 7 example: list comprehensions.

A list comprehension builds a list from a sequence in one expression:

    [<map expression> for <name> in <sequence> if <filter expression>]

Run this file:    python3 comprehensions.py

For each function, say which part of the comprehension maps and which part
filters. Then write the function as a for loop and compare.
"""


def lengths(words):
    """Return the list of the lengths of the strings of the list words.

    A comprehension that only maps.

    >>> lengths(["to", "be", "or", "not"])
    [2, 2, 2, 3]
    """
    return [len(word) for word in words]


def divisors(n):
    """Return the list of the positive integers that divide n, for n >= 1.

    A comprehension that only filters.

    >>> divisors(12)
    [1, 2, 3, 4, 6, 12]
    >>> divisors(7)
    [1, 7]
    """
    return [d for d in range(1, n + 1) if n % d == 0]


def is_perfect(n):
    """Return True if n is the sum of its divisors that are smaller than n.

    >>> is_perfect(6)
    True
    >>> is_perfect(12)
    False
    """
    return sum([d for d in divisors(n) if d < n]) == n


def perfect_numbers(limit):
    """Return the list of the perfect numbers from 1 to limit.

    >>> perfect_numbers(500)
    [6, 28, 496]
    """
    return [n for n in range(1, limit + 1) if is_perfect(n)]


def is_prime(n):
    """Return True if the integer n is a prime number.

    A variation: all() asks whether every item of a list is true.

    >>> is_prime(13)
    True
    >>> is_prime(15)
    False
    >>> is_prime(1)
    False
    """
    return n >= 2 and all([n % d != 0 for d in range(2, n) if d * d <= n])


def primes_up_to(n):
    """Return the list of the prime numbers from 2 to n.

    >>> primes_up_to(30)
    [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    """
    return [k for k in range(2, n + 1) if is_prime(k)]


def squares_of_odd(s):
    """Return the list of the squares of the odd numbers of the sequence s.

    A comprehension that filters and maps.

    >>> squares_of_odd([1, 2, 3, 4, 5])
    [1, 9, 25]
    >>> squares_of_odd(range(10, 14))
    [121, 169]
    """
    return [x * x for x in s if x % 2 == 1]


def prime_sum_pairs(n):
    """Return the list of (i, j, i + j) for 1 <= j < i <= n with a prime sum.

    Two for clauses: the first one is the outer loop.

    >>> prime_sum_pairs(4)
    [(2, 1, 3), (3, 2, 5), (4, 1, 5), (4, 3, 7)]
    """
    return [(i, j, i + j)
            for i in range(1, n + 1)
            for j in range(1, i)
            if is_prime(i + j)]


def right_triangles(limit):
    """Return the list of (a, b, c) with a < b < c <= limit and a*a + b*b == c*c.

    A variation with three for clauses.

    >>> right_triangles(13)
    [(3, 4, 5), (6, 8, 10), (5, 12, 13)]
    """
    return [(a, b, c)
            for c in range(1, limit + 1)
            for b in range(1, c)
            for a in range(1, b)
            if a * a + b * b == c * c]


def high_scorers(scores, limit):
    """Return the names of the (name, score) tuples with a score of at least limit.

    The header of the comprehension unpacks every tuple.

    >>> high_scorers([("Ada", 90), ("Alan", 85), ("Grace", 95)], 90)
    ['Ada', 'Grace']
    """
    return [name for name, score in scores if score >= limit]


words = "the structure and interpretation of computer programs".split()

print("Mapping, filtering, and both")
print("  the words:", words)
print("  their lengths:", lengths(words))
print("  the long ones:", [word for word in words if len(word) > 8])
print("  their first letters:", [word[0].upper() for word in words if len(word) > 3])
print("  squares_of_odd(range(1, 10)) =", squares_of_odd(range(1, 10)))

print()
print("A comprehension is often one step on the way to a number")
print("  the longest word has", max(lengths(words)), "letters")
print("  all the words together have", sum(lengths(words)), "letters")
print("  is some word longer than 12 letters?", any([n > 12 for n in lengths(words)]))
print("  is every word longer than 1 letter?", all([n > 1 for n in lengths(words)]))

print()
print("Numbers")
print("  divisors(28) =", divisors(28))
print("  perfect_numbers(500) =", perfect_numbers(500))
print("  primes_up_to(50) =", primes_up_to(50))

print()
print("More than one for clause")
print("  prime_sum_pairs(5) =", prime_sum_pairs(5))
print("  right_triangles(20) =", right_triangles(20))

print()
print("Tuples in the header")
scores = [("Ada", 90), ("Alan", 85), ("Grace", 95)]
print("  high_scorers(scores, 90) =", high_scorers(scores, 90))
print("  the best score:", max([score for name, score in scores]))
