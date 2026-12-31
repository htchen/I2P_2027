"""Week 10 example: a table of answers.

A tree recursion often computes the same value again and again. A function
that keeps its results in a dictionary computes every value once. This is
memoization: it buys time with memory.

Run this file:    python3 memoization.py

Before you run it: fib(25) by tree recursion makes 242785 calls. How many
calls does fib_memo(25) make if the table is empty at the start?
"""

calls = {"fib": 0, "fib_memo": 0}    # how often each function was called


def fib(n):
    """Return the Fibonacci number of n, by tree recursion.

    >>> [fib(n) for n in range(10)]
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    calls["fib"] = calls["fib"] + 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


fib_table = {}


def fib_memo(n):
    """Return the Fibonacci number of n. Every value is computed once and
    then kept in fib_table.

    >>> fib_memo(60)
    1548008755920
    """
    calls["fib_memo"] = calls["fib_memo"] + 1
    if n < 2:
        return n
    if n not in fib_table:
        fib_table[n] = fib_memo(n - 1) + fib_memo(n - 2)
    return fib_table[n]


def memo(f):
    """Return a function that computes f(x) once for each x, and then
    remembers.

    >>> square = memo(lambda x: x * x)
    >>> square(12), square(12)
    (144, 144)
    """
    table = {}
    def memoized(x):
        if x not in table:
            table[x] = f(x)
        return table[x]
    return memoized


def count_partitions(n, m):
    """Return the number of ways to write n as a sum of positive whole
    numbers that are at most m, by tree recursion.

    >>> count_partitions(6, 4)
    9
    """
    if n == 0:
        return 1
    if n < 0 or m == 0:
        return 0
    return count_partitions(n - m, m) + count_partitions(n, m - 1)


def partitions_memo(n, m):
    """Return the number of ways to write n as a sum of positive whole
    numbers that are at most m. The table has a pair of numbers as its key,
    and it belongs to this one call.

    >>> partitions_memo(6, 4)
    9
    >>> partitions_memo(100, 100)
    190569292
    """
    table = {}
    def ways(n, m):
        if n == 0:
            return 1
        if n < 0 or m == 0:
            return 0
        if (n, m) not in table:
            table[(n, m)] = ways(n - m, m) + ways(n, m - 1)
        return table[(n, m)]
    return ways(n, m)


def choose(n, k):
    """Return the number of ways to choose k of n things.

    A variation: Pascal's rule of Week 8 with a table. The table is a
    global name, so it lives on from call to call.

    >>> choose(5, 2)
    10
    >>> choose(60, 30)
    118264581564861424
    """
    if k == 0 or k == n:
        return 1
    if (n, k) not in choose_table:
        choose_table[(n, k)] = choose(n - 1, k - 1) + choose(n - 1, k)
    return choose_table[(n, k)]


choose_table = {}


def steps_to_one(n):
    """Return the number of steps in which n reaches 1 by the rule: halve an
    even number, and replace an odd number n by 3 * n + 1.

    A variation: the keys are not known in advance, and many of them are
    much larger than the argument. A dictionary does not mind.

    >>> steps_to_one(1), steps_to_one(6), steps_to_one(27)
    (0, 8, 111)
    """
    if n == 1:
        return 0
    if n not in steps_table:
        if n % 2 == 0:
            steps_table[n] = 1 + steps_to_one(n // 2)
        else:
            steps_table[n] = 1 + steps_to_one(3 * n + 1)
    return steps_table[n]


steps_table = {}

tickets = [0]                        # how many tickets were given out


def next_ticket(prefix):
    """Return a new ticket: the prefix and the next number.

    This function is not pure: every call returns another ticket.

    >>> tickets[0] = 0
    >>> next_ticket("A"), next_ticket("A")
    ('A1', 'A2')
    """
    tickets[0] = tickets[0] + 1
    return prefix + str(tickets[0])


print("The same value, again and again")
for n in (10, 20, 25):
    calls["fib"] = 0
    calls["fib_memo"] = 0
    fib_table.clear()
    print(f"  fib({n}) = {fib(n)}: {calls['fib']} calls;", end="")
    print(f" fib_memo({n}) = {fib_memo(n)}: {calls['fib_memo']} calls")
print("  fib_memo(25) again, with the table filled:", end=" ")
calls["fib_memo"] = 0
fib_memo(25)
print(calls["fib_memo"], "call")
print("  fib_memo(90):", fib_memo(90), " and the table has", len(fib_table), "entries")

print()
print("The pattern as a function")
slow = fib
fib = memo(fib)
calls["fib"] = 0
print("  after fib = memo(fib): fib(60) =", fib(60),
      "with", calls["fib"], "calls of the old fib")
fib = slow

print()
print("A table with pairs as keys")
print("  partitions of 6 with parts up to 4:",
      count_partitions(6, 4), partitions_memo(6, 4))
print("  partitions of 100:", partitions_memo(100, 100))
print("  choose(60, 30):", choose(60, 30),
      " with", len(choose_table), "entries in the table")

print()
print("Keys that nobody knows in advance")
longest = 1
for n in range(1, 10001):
    if steps_to_one(n) > steps_to_one(longest):
        longest = n
print("  below 10001, the longest way to 1 starts at", longest,
      "and takes", steps_to_one(longest), "steps")
print("  the table has", len(steps_table),
      "entries, and its largest key is", max(steps_table))

print()
print("Only a pure function may be memoized")
print("  three tickets:", [next_ticket("A") for _ in range(3)])
remembered = memo(next_ticket)
print("  three tickets from the memoized function:",
      [remembered("A") for _ in range(3)])
