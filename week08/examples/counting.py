"""Week 8 example: recursions that count.

To count possibilities, split them by a first decision into cases that do
not overlap and leave nothing out, and add the results. A solved problem
counts 1; a problem that cannot be solved any more counts 0.

Run this file:    python3 counting.py

For each function, say what the first decision is and what each recursive
call stands for. Then change the coins at the bottom and run it again.
"""


def count_stairs(n):
    """Return the number of ways to climb n steps, 1 or 2 steps at a time.

    >>> count_stairs(3)
    3
    >>> [count_stairs(n) for n in range(1, 9)]
    [1, 2, 3, 5, 8, 13, 21, 34]
    """
    if n == 0:
        return 1
    if n < 0:
        return 0
    return count_stairs(n - 1) + count_stairs(n - 2)


def count_paths(rows, columns):
    """Return the number of paths from the top left to the bottom right
    square of a board, moving one square right or down at a time.

    >>> count_paths(2, 2)
    2
    >>> count_paths(3, 7)
    28
    """
    if rows == 1 or columns == 1:
        return 1
    return count_paths(rows - 1, columns) + count_paths(rows, columns - 1)


def count_partitions(n, m):
    """Return the number of ways to write n as a sum of positive integers
    that are at most m. The order of the parts does not matter.

    >>> count_partitions(6, 4)
    9
    >>> count_partitions(5, 5)
    7
    """
    if n == 0:
        return 1
    if n < 0 or m == 0:
        return 0
    return count_partitions(n - m, m) + count_partitions(n, m - 1)


def count_change(amount, coins):
    """Return the number of ways to pay amount with coins of the given kinds.

    coins is a tuple of different positive integers.

    >>> count_change(100, (50, 25, 10, 5, 1))
    292
    >>> count_change(11, (10, 5, 1))
    4
    """
    if amount == 0:
        return 1
    if amount < 0 or len(coins) == 0:
        return 0
    with_first = count_change(amount - coins[0], coins)
    without_first = count_change(amount, coins[1:])
    return with_first + without_first


def count_exact(amount, coins):
    """Return the number of ways to pay amount when each coin of the tuple
    coins may be used at most once.

    A variation of count_change: a coin that has been used is gone, so both
    recursive calls go on with coins[1:].

    >>> count_exact(6, (1, 2, 3, 4, 5))
    3
    >>> count_exact(10, (5, 5, 5))
    3
    """
    if amount == 0:
        return 1
    if amount < 0 or len(coins) == 0:
        return 0
    with_first = count_exact(amount - coins[0], coins[1:])
    without_first = count_exact(amount, coins[1:])
    return with_first + without_first


def change_calls(amount, coins):
    """Return the number of calls that count_change(amount, coins) makes.

    A variation: the count follows the recursion of count_change.

    >>> change_calls(11, (10, 5, 1))
    51
    """
    if amount <= 0 or len(coins) == 0:
        return 1
    return 1 + change_calls(amount - coins[0], coins) + change_calls(amount, coins[1:])


print("Climbing stairs and walking on a board")
print("  ways to climb 1 to 10 steps:", [count_stairs(n) for n in range(1, 11)])
print("  paths on a board of 3 rows and 7 columns:", count_paths(3, 7))

print()
print("Partitions")
print("  of 6, with parts up to 4:", count_partitions(6, 4))
print("  of 1 to 10, with any parts:", [count_partitions(n, n) for n in range(1, 11)])

print()
print("Counting change")
us = (50, 25, 10, 5, 1)
taiwan = (50, 10, 5, 1)
print("  100 with", us, ":", count_change(100, us), "ways")
print("  100 with", taiwan, ":", count_change(100, taiwan), "ways")
print("  the order of the kinds does not matter:",
      count_change(100, (1, 5, 10, 25, 50)))
print("  a partition is change with the coins m, ..., 1:",
      count_change(6, (4, 3, 2, 1)) == count_partitions(6, 4))

print()
print("The price")
print("  calls for 100 with", us, ":", change_calls(100, us))
print("  calls for 100 with (1, 5, 10, 25, 50):", change_calls(100, (1, 5, 10, 25, 50)))

print()
print("Every coin at most once")
print("  6 from (1, 2, 3, 4, 5):", count_exact(6, (1, 2, 3, 4, 5)), "ways")
