"""Week 8 example: a tree-recursive process and its price.

fib calls itself twice, so its calls form a tree. This file counts the
calls, shows the order in which they are made, and compares the process
with a loop.

Run this file:    python3 tree_recursion.py

Draw the tree of calls of fib(5) on paper before you run it, and check your
drawing against the trail that the file prints.
"""


def fib(n):
    """Return the Fibonacci number at position n, with a tree-recursive process.

    >>> fib(6)
    8
    >>> [fib(k) for k in range(10)]
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def fib_calls(n):
    """Return the number of calls that fib(n) makes, the first one included.

    The count follows the same recursion as fib itself.

    >>> [fib_calls(n) for n in range(8)]
    [1, 1, 3, 5, 9, 15, 25, 41]
    """
    if n < 2:
        return 1
    return 1 + fib_calls(n - 1) + fib_calls(n - 2)


def trail(n):
    """Return the arguments of the calls of fib(n), in the order of the calls.

    >>> trail(3)
    [3, 2, 1, 0, 1]
    >>> len(trail(5)) == fib_calls(5)
    True
    """
    if n < 2:
        return [n]
    return [n] + trail(n - 1) + trail(n - 2)


def deepest(n):
    """Return the largest number of frames of fib that exist at one time
    while fib(n) runs.

    >>> deepest(5)
    5
    >>> deepest(1)
    1
    """
    if n < 2:
        return 1
    return 1 + max(deepest(n - 1), deepest(n - 2))


def fib_iter(n):
    """Return the Fibonacci number at position n, with an iterative process.

    >>> fib_iter(6)
    8
    >>> fib_iter(100)
    354224848179261915075
    """
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def calls_by_formula(n):
    """Return the number of calls of fib(n) without counting them.

    A variation: the number of calls is 2 * fib(n + 1) - 1.

    >>> calls_by_formula(7) == fib_calls(7)
    True
    """
    return 2 * fib_iter(n + 1) - 1


print("The tree of calls of fib(5)")
print("  the calls, in order:", trail(5))
print("  number of calls:", fib_calls(5), "  frames at one time:", deepest(5))

print()
print("How the tree grows")
for n in [5, 10, 15, 20, 25]:
    print(f"  fib({n}) = {fib(n)}: {fib_calls(n)} calls, at most {deepest(n)} frames")

print()
print("One step further multiplies the calls by about 1.618")
for n in [10, 20]:
    print(f"  calls({n + 1}) / calls({n}) =", fib_calls(n + 1) / fib_calls(n))

print()
print("A loop takes n steps")
print("  fib_iter(100) =", fib_iter(100))
print("  the tree recursion would need", calls_by_formula(100), "calls")
