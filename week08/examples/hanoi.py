"""Week 8 example: the Towers of Hanoi.

The puzzle has three pegs and n disks of different sizes. The disks start
on peg 1, the largest at the bottom, and have to move to peg 3. Only the
top disk of a peg moves, and a disk never lies on a smaller disk.

The recursive solution trusts the solution for n - 1 disks twice. This file
also replays the moves, so that you can watch the pegs and check that every
move is legal.

Run this file:    python3 hanoi.py

Change DISKS at the bottom to 4 and count the lines before you run it.
"""


def hanoi(n, start, end):
    """Return the list of moves that take n disks from peg start to peg end.

    The pegs have the numbers 1, 2, and 3. A move is a tuple (from, to).

    >>> hanoi(1, 1, 3)
    [(1, 3)]
    >>> hanoi(2, 1, 3)
    [(1, 2), (1, 3), (2, 3)]
    """
    if n == 0:
        return []
    spare = 6 - start - end
    before = hanoi(n - 1, start, spare)
    after = hanoi(n - 1, spare, end)
    return before + [(start, end)] + after


def hanoi_moves(n):
    """Return the number of moves that take a tower of n disks to another peg.

    >>> hanoi_moves(3)
    7
    >>> hanoi_moves(64)
    18446744073709551615
    """
    if n == 0:
        return 0
    smaller = hanoi_moves(n - 1)
    return smaller + 1 + smaller


def start_pegs(n):
    """Return the three pegs at the start: all n disks on the first peg.

    The pegs are a tuple of three lists. A list holds the sizes of the
    disks of one peg, from the bottom to the top.

    >>> start_pegs(3)
    ([3, 2, 1], [], [])
    """
    return (list(range(n, 0, -1)), [], [])


def move_disk(pegs, start, end):
    """Return the pegs after the top disk of peg start has moved to peg end.

    The move must be legal. The argument is not changed: the result is a
    new tuple of lists.

    >>> move_disk(([3, 2, 1], [], []), 1, 3)
    ([3, 2], [], [1])
    >>> move_disk(([3, 2], [], [1]), 1, 2)
    ([3], [2], [1])
    """
    source = pegs[start - 1]
    target = pegs[end - 1]
    assert len(source) > 0, "there is no disk to move"
    disk = source[-1]
    assert len(target) == 0 or target[-1] > disk, "a disk on a smaller disk"
    result = []
    for number in [1, 2, 3]:
        if number == start:
            result = result + [source[:-1]]
        elif number == end:
            result = result + [target + [disk]]
        else:
            result = result + [pegs[number - 1]]
    return tuple(result)


def replay(pegs, moves):
    """Return the pegs after all the moves, in order, have been made.

    >>> replay(start_pegs(2), hanoi(2, 1, 3))
    ([], [], [2, 1])
    >>> replay(start_pegs(5), hanoi(5, 1, 2))
    ([], [5, 4, 3, 2, 1], [])
    """
    for start, end in moves:
        pegs = move_disk(pegs, start, end)
    return pegs


DISKS = 3

print("The moves for", DISKS, "disks")
pegs = start_pegs(DISKS)
print("  start:           ", pegs)
for start, end in hanoi(DISKS, 1, 3):
    pegs = move_disk(pegs, start, end)
    print(f"  disk {pegs[end - 1][-1]} from {start} to {end}:", pegs)

print()
print("The number of moves doubles, and one more")
print("  ", [hanoi_moves(n) for n in range(1, 11)])
print("  the largest of 4 disks moves once, in the middle of the",
      hanoi_moves(4), "moves:", hanoi(4, 1, 3)[7], "at position 7")

print()
print("The legend of the 64 disks")
seconds = hanoi_moves(64)
print("  moves:", seconds)
print("  at one move a second:", seconds // (60 * 60 * 24 * 365), "years")
