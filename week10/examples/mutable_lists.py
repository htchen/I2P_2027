"""Week 10 example: lists that change, and lists with several names.

A list is an object that can change. Two names can be bound to one list,
and a change made through one name shows through the other. This file
repeats the experiments of the lecture and adds a few functions that change
their argument in place.

Run this file:    python3 mutable_lists.py

Before you run it: after

    a = [1, 2, 3]
    b = a
    c = a[:]
    a.append(4)

what are b and c?
"""


def add_twice(s, x):
    """Add the item x two times at the end of the list s. Return None.

    >>> numbers = [1, 2]
    >>> add_twice(numbers, 5)
    >>> numbers
    [1, 2, 5, 5]
    """
    s.append(x)
    s.append(x)


def with_two_more(s, x):
    """Return a new list: the items of the list s, and x two times.

    >>> numbers = [1, 2]
    >>> with_two_more(numbers, 5)
    [1, 2, 5, 5]
    >>> numbers
    [1, 2]
    """
    return s + [x, x]


def reverse_in_place(s):
    """Reverse the order of the items of the list s. Return None.

    >>> letters = list("abcde")
    >>> reverse_in_place(letters)
    >>> letters
    ['e', 'd', 'c', 'b', 'a']
    """
    i, j = 0, len(s) - 1
    while i < j:
        s[i], s[j] = s[j], s[i]
        i, j = i + 1, j - 1


def rotate_left(s):
    """Move the first item of the list s to its end. Return None.

    A variation: one item is taken out with pop and put back with append.

    >>> queue = ["ann", "bob", "cho"]
    >>> rotate_left(queue)
    >>> queue
    ['bob', 'cho', 'ann']
    >>> empty = []
    >>> rotate_left(empty)
    >>> empty
    []
    """
    if len(s) > 0:
        s.append(s.pop(0))


def keep_if(f, s):
    """Remove from the list s every item x for which f(x) is false. Return
    None.

    A variation: the list is rebuilt in a second list, and then all its
    items are replaced at once. No item is removed while a for statement
    walks over the list.

    >>> numbers = [5, 2, 8, 2, 9, 1]
    >>> keep_if(lambda x: x > 2, numbers)
    >>> numbers
    [5, 8, 9]
    """
    kept = []
    for x in s:
        if f(x):
            kept.append(x)
    s[:] = kept


def blank_grid(rows, columns):
    """Return a grid of zeros as a list of rows that are separate lists.

    >>> grid = blank_grid(2, 3)
    >>> grid[0][0] = 7
    >>> grid
    [[7, 0, 0], [0, 0, 0]]
    """
    return [[0] * columns for _ in range(rows)]


def column(grid, c):
    """Return the items of column c of the grid as a new list.

    >>> column([[1, 2, 3], [4, 5, 6]], 1)
    [2, 5]
    """
    return [row[c] for row in grid]


print("Two names, one list")
a = [1, 2, 3]
b = a
c = a[:]
a.append(4)
print("  a:", a, " b:", b, " c:", c)
print("  a is b:", a is b, "  a is c:", a is c, "  a == c:", a == c)
c.append(4)
print("  after c.append(4):  a == c:", a == c, "  a is c:", a is c)

print()
print("A function can change its argument, or return something new")
numbers = [1, 2]
print("  with_two_more(numbers, 5) returns", with_two_more(numbers, 5),
      "and numbers is", numbers)
print("  add_twice(numbers, 5) returns", add_twice(numbers, 5),
      "and numbers is", numbers)

print()
print("Methods that change the list return None")
cards = [7, 2, 9, 4]
print("  sorted(cards):", sorted(cards), " cards:", cards)
print("  cards.sort():", cards.sort(), " cards:", cards)

print()
print("In place")
letters = list("abcde")
reverse_in_place(letters)
print("  reverse_in_place:", letters)
rotate_left(letters)
print("  rotate_left:     ", letters)
keep_if(lambda letter: letter != "c", letters)
print("  keep_if not 'c': ", letters)

print()
print("Lists inside lists")
shared = [[0] * 3] * 2
grid = blank_grid(2, 3)
shared[0][0] = 7
grid[0][0] = 7
print("  [[0] * 3] * 2 after one assignment:  ", shared, " one row, twice")
print("  blank_grid(2, 3) after one assignment:", grid, " two rows")
print("  shared[0] is shared[1]:", shared[0] is shared[1],
      "  grid[0] is grid[1]:", grid[0] is grid[1])

print()
print("A copy of the outer list shares the rows")
copy = grid[:]
copy[1][2] = 5
copy.append([9, 9, 9])
print("  grid:", grid)
print("  copy:", copy)
print("  column 2 of grid:", column(grid, 2))
