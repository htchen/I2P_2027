"""Week 8 example: recursions that list every possibility.

A recursion that counts becomes one that lists when its values change from
numbers to lists: 1 becomes [[]], the list of one empty way; 0 becomes [],
the list of no ways; and each case puts its decision in front of every
result of its recursive call.

Run this file:    python3 listing.py

Compare each function with its counting partner in counting.py. Then
predict len(subsets(list(range(10)))) before you try it.
"""


def stair_ways(n):
    """Return the list of all ways to climb n steps, 1 or 2 steps at a time.

    A way is the list of its moves.

    >>> stair_ways(3)
    [[1, 1, 1], [1, 2], [2, 1]]
    >>> stair_ways(0)
    [[]]
    """
    if n == 0:
        return [[]]
    if n < 0:
        return []
    with_one = [[1] + way for way in stair_ways(n - 1)]
    with_two = [[2] + way for way in stair_ways(n - 2)]
    return with_one + with_two


def partitions(n, m):
    """Return the list of all partitions of n with parts that are at most m.

    A partition is the list of its parts, the largest part first.

    >>> partitions(4, 2)
    [[2, 2], [2, 1, 1], [1, 1, 1, 1]]
    >>> partitions(3, 3)
    [[3], [2, 1], [1, 1, 1]]
    """
    if n == 0:
        return [[]]
    if n < 0 or m == 0:
        return []
    with_m = [[m] + p for p in partitions(n - m, m)]
    without_m = partitions(n, m - 1)
    return with_m + without_m


def change_ways(amount, coins):
    """Return the list of all ways to pay amount with coins of the given kinds.

    >>> change_ways(12, (10, 5, 2))
    [[10, 2], [5, 5, 2], [2, 2, 2, 2, 2, 2]]
    >>> change_ways(3, (5, 2))
    []
    """
    if amount == 0:
        return [[]]
    if amount < 0 or len(coins) == 0:
        return []
    first_coin = coins[0]
    with_first = [[first_coin] + way
                  for way in change_ways(amount - first_coin, coins)]
    without_first = change_ways(amount, coins[1:])
    return with_first + without_first


def subsets(s):
    """Return the list of all subsets of the list s. A subset is a list.

    The recursive call is made once and its value is named: both cases, the
    first item out and the first item in, need the subsets of the rest.

    >>> subsets([1, 2, 3])
    [[], [3], [2], [2, 3], [1], [1, 3], [1, 2], [1, 2, 3]]
    >>> subsets([])
    [[]]
    """
    if len(s) == 0:
        return [[]]
    without_first = subsets(s[1:])
    with_first = [[s[0]] + t for t in without_first]
    return without_first + with_first


def without(s, x):
    """Return the list of the items of s that are not equal to x.

    >>> without([3, 1, 4], 1)
    [3, 4]
    """
    return [y for y in s if y != x]


def permutations(s):
    """Return the list of all orders of the items of the list s.

    No two items of s are equal. There is one case for every item that may
    come first; the first for clause walks through these cases.

    >>> permutations([1, 2, 3])
    [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    >>> permutations([])
    [[]]
    """
    if len(s) == 0:
        return [[]]
    return [[x] + p for x in s for p in permutations(without(s, x))]


def bit_strings(n):
    """Return the list of all strings of n bits, in increasing order.

    >>> bit_strings(2)
    ['00', '01', '10', '11']
    >>> bit_strings(0)
    ['']
    """
    if n == 0:
        return [""]
    shorter = bit_strings(n - 1)
    return ["0" + s for s in shorter] + ["1" + s for s in shorter]


def choices(options):
    """Return the list of all ways to take one item from each list of options.

    A variation with one case for every item of the first list.

    >>> choices([["tea", "coffee"], ["small", "large"]])
    [['tea', 'small'], ['tea', 'large'], ['coffee', 'small'], ['coffee', 'large']]
    >>> choices([])
    [[]]
    """
    if len(options) == 0:
        return [[]]
    return [[x] + more for x in options[0] for more in choices(options[1:])]


print("Ways to climb 4 steps")
for way in stair_ways(4):
    print("  ", way)

print()
print("Partitions of 5")
for p in partitions(5, 5):
    print("  ", " + ".join([str(part) for part in p]))

print()
print("Ways to pay 12 with coins of 10, 5, and 2")
for way in change_ways(12, (10, 5, 2)):
    print("  ", way)
print("  ways to pay 3 with coins of 5 and 2:", change_ways(3, (5, 2)))

print()
print("Subsets and orders")
print("  subsets of [1, 2, 3]:", subsets([1, 2, 3]))
print("  numbers of subsets:", [len(subsets(list(range(n)))) for n in range(8)])
print("  orders of 'abc':", ["".join(p) for p in permutations(list("abc"))])
print("  numbers of orders:", [len(permutations(list(range(n)))) for n in range(7)])

print()
print("Strings of bits, and one choice from each list")
print("  ", bit_strings(3))
for meal in choices([["tea", "coffee"], ["small", "large"], ["here", "to go"]]):
    print("  ", ", ".join(meal))

print()
print("The empty list of ways and the list of one empty way")
print("  len([]) =", len([]), "  len([[]]) =", len([[]]))
