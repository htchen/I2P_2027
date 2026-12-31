"""Week 12 example: generators that call themselves.

yield from hands on every item of another iterable. With it a generator
function can call itself, and a recursion that built a list of all the
solutions in Week 8 becomes a series that is produced on demand. A search
can then stop at the first solution, and the others are never built.

Run this file:    python3 recursive_generators.py

Before you run it: a list of 30 numbers has 2 ** 30 subsets, more than a
thousand million. How can the file search among them for a subset of
1, 2, ..., 30 with the sum 100 and print the answer at once?
"""

END = ["the end"]    # one object that is an item of no series


def take(n, iterable):
    """Return a list of the first n items of an iterable (of all, if it has fewer).

    >>> take(3, "generator")
    ['g', 'e', 'n']
    """
    it = iter(iterable)
    result = []
    while len(result) < n:
        x = next(it, END)
        if x is END:
            return result
        result.append(x)
    return result


def countdown(n):
    """Yield n, n - 1, ..., 1.

    >>> list(countdown(3))
    [3, 2, 1]
    """
    while n > 0:
        yield n
        n = n - 1


def there_and_back(n):
    """Yield 1, 2, ..., n, and then n, ..., 2, 1.

    >>> list(there_and_back(3))
    [1, 2, 3, 3, 2, 1]
    """
    yield from range(1, n + 1)
    yield from countdown(n)


def nest(n):
    """Yield n, then everything that nest(n - 1) yields, then n again.

    >>> list(nest(3))
    [3, 2, 1, 1, 2, 3]
    >>> list(nest(0))
    []
    """
    if n > 0:
        yield n
        yield from nest(n - 1)
        yield n


class Tree:
    """A tree: a label and a list of branches, which are trees.

    >>> t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
    >>> t
    Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
    """
    def __init__(self, label, branches=()):
        self.label = label
        self.branches = list(branches)
    def is_leaf(self):
        return len(self.branches) == 0
    def __repr__(self):
        if self.is_leaf():
            return f"Tree({repr(self.label)})"
        return f"Tree({repr(self.label)}, {repr(self.branches)})"


def labels(t):
    """Yield the labels of the tree t: its own label, then branch by branch.

    >>> t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
    >>> list(labels(t))
    [1, 2, 4, 5, 3]
    """
    yield t.label
    for b in t.branches:
        yield from labels(b)


def leaves(t):
    """Yield the labels of the leaves of the tree t, from left to right.

    >>> t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
    >>> list(leaves(t))
    [4, 5, 3]
    """
    if t.is_leaf():
        yield t.label
    for b in t.branches:
        yield from leaves(b)


def paths(t):
    """Yield every path from the root of t to a leaf, as a list of labels.

    >>> t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
    >>> list(paths(t))
    [[1, 2, 4], [1, 2, 5], [1, 3]]
    """
    if t.is_leaf():
        yield [t.label]
    for b in t.branches:
        for path in paths(b):
            yield [t.label] + path


def subsets(s):
    """Yield every subset of the list s. A subset is a list.

    >>> list(subsets([1, 2, 3]))
    [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    """
    if len(s) == 0:
        yield []
    else:
        for rest in subsets(s[1:]):
            yield rest
            yield [s[0]] + rest


def permutations(s):
    """Yield every order of the items of the list s. No two items are equal.

    >>> list(permutations([1, 2, 3]))
    [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    """
    if len(s) == 0:
        yield []
    for k in range(len(s)):
        for rest in permutations(s[:k] + s[k + 1:]):
            yield [s[k]] + rest


def partitions(n, m):
    """Yield every partition of n with parts that are at most m.

    A partition is the list of its parts, the largest part first.

    >>> list(partitions(4, 2))
    [[2, 2], [2, 1, 1], [1, 1, 1, 1]]
    >>> len(list(partitions(10, 10)))
    42
    """
    if n == 0:
        yield []
    elif n > 0 and m > 0:
        for rest in partitions(n - m, m):
            yield [m] + rest
        yield from partitions(n, m - 1)


def bit_strings(n):
    """Yield every string of n characters "0" and "1", in increasing order.

    >>> list(bit_strings(2))
    ['00', '01', '10', '11']
    """
    if n == 0:
        yield ""
    else:
        for start in bit_strings(n - 1):
            yield start + "0"
            yield start + "1"


print("yield from")
print("  there_and_back(4):", list(there_and_back(4)))
print("  nest(3):", list(nest(3)))

print()
print("A walk through a tree, one label at a time")
t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
print("  the tree:", t)
walk = labels(t)
print("  three calls of next:", next(walk), next(walk), next(walk))
print("  what is left:", list(walk))
print("  leaves:", list(leaves(t)), "  the first leaf:", next(leaves(t)))
print("  paths:", list(paths(t)))

print()
print("All the solutions, on demand")
print("  subsets of 1, 2, 3:", list(subsets([1, 2, 3])))
print("  partitions of 5:", list(partitions(5, 5)))
print("  bit strings of length 3:", list(bit_strings(3)))
print("  the first two orders of twelve items:")
for order in take(2, permutations(list(range(1, 13)))):
    print("   ", order)

print()
print("A search that stops at the first solution")
numbers = list(range(1, 31))
looked_at = 0
for group in subsets(numbers):
    looked_at = looked_at + 1
    if sum(group) == 100:
        break
print("  a subset of 1 to 30 with the sum 100:", group)
print(f"  subsets looked at: {looked_at} of {2 ** 30}")
word = "listen"
for order in permutations(list(word)):
    if "".join(order) == "silent":
        break
print("  an order of the letters of 'listen' that spells 'silent':", order)
first = next(p for p in partitions(30, 30) if len(p) == 7 and p[-1] > 3)
print("  a partition of 30 into seven parts that are all above 3:", first)
