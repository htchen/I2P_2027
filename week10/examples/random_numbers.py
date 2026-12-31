"""Week 10 example: random numbers, and an experiment with them.

A function that returns another number at every call needs state. With such
a function a program can make experiments: it repeats a trial many times
and counts how often it succeeds. This is the Monte Carlo method of SICP
section 3.1.2.

Run this file:    python3 random_numbers.py

Before you run it: two whole numbers are chosen at random. What do you
think is the chance that they have no common divisor except 1: about 0.3,
about 0.6, or about 0.9?
"""


def make_random(seed):
    """Return a function that returns the next number of a fixed sequence.

    The numbers lie between 1 and 2147483646, and they look random.

    >>> random = make_random(1)
    >>> random(), random()
    (16807, 282475249)
    """
    def random():
        nonlocal seed
        seed = (seed * 16807) % 2147483647
        return seed
    return random


def make_die(sides, seed):
    """Return a function that throws a die with the given number of sides.

    >>> die = make_die(6, 1)
    >>> [die() for _ in range(12)]
    [2, 2, 6, 3, 5, 3, 1, 3, 6, 2, 1, 6]
    """
    random = make_random(seed)
    def die():
        return random() % sides + 1
    return die


def gcd(a, b):
    """Return the greatest common divisor of a and b.

    >>> gcd(12, 18), gcd(7, 20)
    (6, 1)
    """
    while b != 0:
        a, b = b, a % b
    return a


def monte_carlo(trials, experiment):
    """Run the experiment, a function of no arguments that returns True or
    False, the given number of times. Return the fraction of the trials in
    which it returned True.

    >>> coin = make_die(2, 7)
    >>> monte_carlo(1000, lambda: coin() == 1)
    0.487
    """
    passed = 0
    for _ in range(trials):
        if experiment():
            passed = passed + 1
    return passed / trials


def estimate_pi(trials, seed):
    """Return an estimate of pi from the given number of trials.

    Two whole numbers chosen at random have no common divisor except 1 with
    the probability 6 / pi ** 2. The experiment measures that probability.

    >>> round(estimate_pi(1000, 1), 4)
    3.1311
    """
    random = make_random(seed)
    def cesaro_test():
        return gcd(random(), random()) == 1
    return (6 / monte_carlo(trials, cesaro_test)) ** 0.5


def next_random(x):
    """Return the number that follows x in the sequence of make_random.

    This is the same rule without state: the caller keeps the number.

    >>> next_random(1), next_random(16807)
    (16807, 282475249)
    """
    return (x * 16807) % 2147483647


def frequencies(die, throws):
    """Return a dictionary from each face of the die to the number of times
    that it came up in the given number of throws.

    >>> table = frequencies(make_die(6, 1), 600)
    >>> sum(table.values()), sorted(table)
    (600, [1, 2, 3, 4, 5, 6])
    """
    table = {}
    for _ in range(throws):
        face = die()
        table[face] = table.get(face, 0) + 1
    return table


print("A sequence that looks random")
random = make_random(1)
print("  the first numbers for the seed 1:", [random() for _ in range(4)])
again = make_random(1)
print("  the same seed, the same numbers: ", [again() for _ in range(4)])

print()
print("A die")
die = make_die(6, 2027)
print("  twenty throws:", [die() for _ in range(20)])
table = frequencies(make_die(6, 2027), 6000)
print("  6000 throws, how often each face came up:")
for face in sorted(table):
    print("   ", face, table[face], "#" * (table[face] // 25))

print()
print("An experiment: do two random numbers have no common divisor?")
for trials in (100, 1000, 10000, 100000):
    random = make_random(42)
    fraction = monte_carlo(trials, lambda: gcd(random(), random()) == 1)
    print(f"  {trials:6d} trials: fraction {fraction:.4f},"
          f" estimate of pi {(6 / fraction) ** 0.5:.4f}")
print("  the exact probability is 6 / pi ** 2 = 0.6079...")

print()
print("Without state, the caller has to carry the number")
x = 1
throws = []
for _ in range(5):
    x = next_random(x)
    throws.append(x % 6 + 1)
print("  five throws:", throws, " and the caller must keep x =", x)
