"""Week 11 example: trees made of objects.

A Tree is an object with a label and a list of branches, which are trees.
The functions of Week 8 work on it with dots in place of selectors, and
new ones can change a tree in place. A second class, SearchTree, keeps
numbers in order in a tree that grows by assignment.

Run this file:    python3 trees.py

Before you run it: the numbers 5, 2, 8, 1, 9, 3 are put into an empty
SearchTree in this order. Which number is at the root, and what does
in_order() return?
"""


class Tree:
    """A tree: a label and a list of branches, each of which is a tree.

    >>> t = Tree(1, [Tree(2), Tree(3, [Tree(4)])])
    >>> t
    Tree(1, [Tree(2), Tree(3, [Tree(4)])])
    >>> t.label, t.branches[1].label, t.branches[0].is_leaf()
    (1, 3, True)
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


def count_leaves(t):
    """Return the number of leaves of the tree t.

    >>> count_leaves(Tree(1, [Tree(2), Tree(3, [Tree(4), Tree(5)])]))
    3
    """
    if t.is_leaf():
        return 1
    return sum([count_leaves(b) for b in t.branches])


def height(t):
    """Return the number of steps from the root of t to its deepest leaf.

    >>> height(Tree(1)), height(Tree(1, [Tree(2), Tree(3, [Tree(4)])]))
    (0, 2)
    """
    if t.is_leaf():
        return 0
    return 1 + max([height(b) for b in t.branches])


def map_in_place(f, t):
    """Replace every label x of the tree t by f(x).

    >>> t = Tree(1, [Tree(2), Tree(3, [Tree(4)])])
    >>> map_in_place(lambda x: 10 * x, t)
    >>> t
    Tree(10, [Tree(20), Tree(30, [Tree(40)])])
    """
    t.label = f(t.label)
    for b in t.branches:
        map_in_place(f, b)


def prune(t, keep):
    """Cut off every branch of the tree t whose label does not satisfy the
    function keep, with everything below it. The root always stays.

    A variation: the list of branches is replaced by a shorter list, so the
    shape of the tree changes, and not only its labels.

    >>> t = Tree(1, [Tree(-2, [Tree(3)]), Tree(4, [Tree(-5), Tree(6)])])
    >>> prune(t, lambda x: x > 0)
    >>> t
    Tree(1, [Tree(4, [Tree(6)])])
    """
    t.branches = [b for b in t.branches if keep(b.label)]
    for b in t.branches:
        prune(b, keep)


def outline(t, depth=0):
    """Return a list of lines that show the tree t, every label two spaces
    further to the right than the label above it.

    >>> outline(Tree("a", [Tree("b", [Tree("c")]), Tree("d")]))
    ['a', '  b', '    c', '  d']
    """
    lines = ["  " * depth + str(t.label)]
    for b in t.branches:
        lines.extend(outline(b, depth + 1))
    return lines


class SearchTree:
    """A set of numbers in a binary tree. Every node holds one number. The
    smaller numbers are in the tree on its left, and the larger numbers in
    the tree on its right. A tree that is not there yet is None.

    A variation: Week 9 kept such a set in tuples, and adding a number
    built a new tree. Here insert changes the tree: it assigns a new node
    to the left or the right of a node that is already there.

    >>> s = SearchTree(5)
    >>> for x in [2, 8, 1, 9, 3, 8]:
    ...     s.insert(x)
    >>> s.in_order()
    [1, 2, 3, 5, 8, 9]
    >>> s.contains(3), s.contains(4)
    (True, False)
    >>> s.left.entry, s.right.entry, s.left.right.entry
    (2, 8, 3)
    """
    def __init__(self, entry):
        self.entry = entry
        self.left = None
        self.right = None
    def insert(self, x):
        """Put the number x into the tree, unless it is there already."""
        if x < self.entry:
            if self.left is None:
                self.left = SearchTree(x)
            else:
                self.left.insert(x)
        elif x > self.entry:
            if self.right is None:
                self.right = SearchTree(x)
            else:
                self.right.insert(x)
    def contains(self, x):
        """Return True if the number x is in the tree."""
        if x == self.entry:
            return True
        below = self.left if x < self.entry else self.right
        return below is not None and below.contains(x)
    def in_order(self):
        """Return a list of the numbers of the tree in increasing order."""
        smaller = [] if self.left is None else self.left.in_order()
        larger = [] if self.right is None else self.right.in_order()
        return smaller + [self.entry] + larger


print("A tree of objects")
t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3, [Tree(6)])])
print("  t:", t)
print("  count_leaves:", count_leaves(t), "  height:", height(t))
for line in outline(t):
    print("    " + line)

print()
print("Changes in place")
t.branches[1].label = 30
t.branches[1].branches.append(Tree(7))
print("  after an assignment to a label and an append to a list of branches:")
print("  t:", t)
map_in_place(lambda x: x * x, t)
print("  after map_in_place with the square:")
print("  t:", t)
prune(t, lambda x: x % 2 == 0)
print("  after prune, which keeps the branches with even labels:")
print("  t:", t)

print()
print("A search tree that grows")
s = SearchTree(5)
for x in [2, 8, 1, 9, 3]:
    s.insert(x)
print("  the root:", s.entry, "  its left and right:", s.left.entry, s.right.entry)
print("  in_order():", s.in_order())
print("  contains(3), contains(4):", s.contains(3), s.contains(4))
row = SearchTree(1)
for x in range(2, 9):
    row.insert(x)
depth, node = 0, row
while node.right is not None:
    depth, node = depth + 1, node.right
print("  numbers that arrive in order make a tree with one long branch:",
      depth, "steps deep")
