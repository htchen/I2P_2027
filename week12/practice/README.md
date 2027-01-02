# Week 12 Practice — Iterators and Generators

19 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_the_item_at_a_position.py
   ```

   No output means that every example passed. Add `-v` to see each example.

The examples are only examples. The online judge runs more tests in four groups: basic inputs, general cases, edge cases, and advanced cases (larger inputs or efficiency).

Three rules hold for every problem, here and in the examinations:

- A function *returns* its result. It prints nothing, unless the problem asks for output.
- The type of a result matters: `4` and `4.0` are different results.
- **Restrictions** are part of the problem. A solution that breaks one receives no credit, even if its results are correct.

## Problems

| # | Problem | Level | Minutes | File |
|---|---------|-------|---------|------|
| 1 | [The Item at a Position](#p01-the-item-at-a-position) | Fundamental | 8 | [`p01_the_item_at_a_position.py`](p01_the_item_at_a_position.py) |
| 2 | [Multiples Without End](#p02-multiples-without-end) | Fundamental | 8 | [`p02_multiples_without_end.py`](p02_multiples_without_end.py) |
| 3 | [Every Other Item](#p03-every-other-item) | Fundamental | 8 | [`p03_every_other_item.py`](p03_every_other_item.py) |
| 4 | [Round and Round](#p04-round-and-round) | Fundamental | 8 | [`p04_round_and_round.py`](p04_round_and_round.py) |
| 5 | [Fix the Shares](#p05-fix-the-shares) | Fundamental | 8 | [`p05_fix_the_shares.py`](p05_fix_the_shares.py) |
| 6 | [The Leading Items](#p06-the-leading-items) | Standard | 12 | [`p06_the_leading_items.py`](p06_the_leading_items.py) |
| 7 | [Taking Turns](#p07-taking-turns) | Standard | 15 | [`p07_taking_turns.py`](p07_taking_turns.py) |
| 8 | [Chunks](#p08-chunks) | Standard | 15 | [`p08_chunks.py`](p08_chunks.py) |
| 9 | [Each Value Once](#p09-each-value-once) | Standard | 12 | [`p09_each_value_once.py`](p09_each_value_once.py) |
| 10 | [Find and Fix: In Order?](#p10-find-and-fix-in-order) | Standard | 15 | [`p10_find_and_fix_in_order.py`](p10_find_and_fix_in_order.py) |
| 11 | [Merge Sorted Iterators](#p11-merge-sorted-iterators) | Intermediate | 20 | [`p11_merge_sorted_iterators.py`](p11_merge_sorted_iterators.py) |
| 12 | [Runs, One at a Time](#p12-runs-one-at-a-time) | Intermediate | 20 | [`p12_runs_one_at_a_time.py`](p12_runs_one_at_a_time.py) |
| 13 | [A Sliding Window](#p13-a-sliding-window) | Intermediate | 20 | [`p13_a_sliding_window.py`](p13_a_sliding_window.py) |
| 14 | [A Search Tree in Order](#p14-a-search-tree-in-order) | Intermediate | 20 | [`p14_a_search_tree_in_order.py`](p14_a_search_tree_in_order.py) |
| 15 | [The Same Fringe](#p15-the-same-fringe) | Challenging | 30 | [`p15_the_same_fringe.py`](p15_the_same_fringe.py) |
| 16 | [Two Readers of One Iterator](#p16-two-readers-of-one-iterator) | Challenging | 30 | [`p16_two_readers_of_one_iterator.py`](p16_two_readers_of_one_iterator.py) |
| 17 | [Write the Tests: Splitting at a Separator](#p17-write-the-tests-splitting-at-a-separator) | Standard | 12 | [`p17_write_the_tests_splitting_at_a_separator.py`](p17_write_the_tests_splitting_at_a_separator.py) |
| 18 | [Read and Rewrite: A Lazy Puzzle](#p18-read-and-rewrite-a-lazy-puzzle) | Intermediate | 20 | [`p18_read_and_rewrite_a_lazy_puzzle.py`](p18_read_and_rewrite_a_lazy_puzzle.py) |
| 19 | [Read and Extend: A Pipeline for Text](#p19-read-and-extend-a-pipeline-for-text) | Intermediate | 25 | [`p19_read_and_extend_a_pipeline_for_text.py`](p19_read_and_extend_a_pipeline_for_text.py) |

---

## P01. The Item at a Position

*Fundamental · about 8 minutes · [`p01_the_item_at_a_position.py`](p01_the_item_at_a_position.py)*

Write `nth(iterable, k)`, which returns the item at position `k` of an
iterable. Positions are counted from 0, as the indices of a list are. If
the iterable has no item at that position, the function returns `None`.

The argument may be any iterable: a list, a string, a range, a dictionary,
or an iterator such as a generator. An iterator cannot be indexed, and it
may have no end, so walk to the item with `iter` and `next`, or with a
`for` statement. Ask the iterable for no more than `k + 1` items. When the
argument is an iterator, the items after position `k` are still in it
after the call.

`k` is an integer that is not negative.

**Restrictions**

- Do not use indexing or slicing.
- Do not import anything.

```python
def nth(iterable, k):
    """Return the item at position k of the iterable, or None if there is none.

    >>> nth([10, 20, 30], 2)
    30
    >>> nth("python", 3)
    'h'
    >>> letters = iter("abcdef")
    >>> nth(letters, 1)
    'b'
    >>> list(letters)
    ['c', 'd', 'e', 'f']
    >>> print(nth([10, 20, 30], 3))
    None
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Multiples Without End

*Fundamental · about 8 minutes · [`p02_multiples_without_end.py`](p02_multiples_without_end.py)*

Write the generator function `multiples(n)`. The generator that it returns
yields the multiples of the integer `n`: first `n` itself, then `2 * n`,
then `3 * n`, and so on. It never ends: whoever uses it decides how many
multiples to take.

Every call of `multiples` returns a new generator, which starts at `n`
again and has a place of its own.

**Restrictions**

- Do not import anything.

```python
def multiples(n):
    """Yield n, 2 * n, 3 * n, ... without end.

    >>> threes = multiples(3)
    >>> next(threes)
    3
    >>> next(threes)
    6
    >>> [next(threes) for _ in range(4)]
    [9, 12, 15, 18]
    >>> tens = multiples(10)
    >>> next(tens), next(threes), next(tens)
    (10, 21, 20)
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. Every Other Item

*Fundamental · about 8 minutes · [`p03_every_other_item.py`](p03_every_other_item.py)*

Write the generator function `every_other(iterable)`. Its generator yields
the items at the positions 0, 2, 4, and so on of the iterable: the first
item, the third, the fifth. The items in between are left out.

The argument may be any iterable, also an iterator that has no end. So the
generator works one item at a time: to yield its first `m` items it asks
the iterable for no more than `2 * m` items.

**Restrictions**

- Do not use indexing or slicing.
- Do not import anything.

```python
def every_other(iterable):
    """Yield the items at the positions 0, 2, 4, ... of the iterable.

    >>> list(every_other([1, 2, 3, 4, 5]))
    [1, 3, 5]
    >>> list(every_other("abcdef"))
    ['a', 'c', 'e']
    >>> squares = every_other(k * k for k in range(10 ** 9))
    >>> next(squares), next(squares), next(squares)
    (0, 4, 16)
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. Round and Round

*Fundamental · about 8 minutes · [`p04_round_and_round.py`](p04_round_and_round.py)*

Write the generator function `cycle(items)`. `items` is a sequence: a list,
a tuple, a string, or a range. The generator yields the items in order, and
after the last one it starts again with the first, without end.

If the sequence is empty there is nothing to yield, and the generator ends
at once.

The tests do not change `items` while a generator is in use.

**Restrictions**

- Do not import anything.

```python
def cycle(items):
    """Yield the items of a sequence again and again, without end.

    >>> lights = cycle(["red", "green", "amber"])
    >>> [next(lights) for _ in range(5)]
    ['red', 'green', 'amber', 'red', 'green']
    >>> [turn for turn, _ in zip(cycle("ab"), range(5))]
    ['a', 'b', 'a', 'b', 'a']
    >>> list(cycle([]))
    []
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Shares

*Fundamental · about 8 minutes · [`p05_fix_the_shares.py`](p05_fix_the_shares.py)*

`shares(amounts)` is meant to return a list with the share of each amount
in the total: the amount divided by the sum of all the amounts. `amounts`
is an iterable of positive numbers. It may be a list, a tuple, or a range,
and it may also be an iterator, such as a generator or the result of `map`.

The function below is right for a list. For some other arguments it
returns a wrong list, and Python reports no error. Find the mistake and
correct it. Change as little as you can.

```python
def shares(amounts):
    """Return the list of the shares of the amounts in their total.

    >>> shares([1, 3])
    [0.25, 0.75]
    >>> shares(iter([1, 3]))
    [0.25, 0.75]
    >>> shares(map(abs, [-5, 1, -2]))
    [0.625, 0.125, 0.25]
    """
    total = sum(amounts)
    return [amount / total for amount in amounts]
```

---

## P06. The Leading Items

*Standard · about 12 minutes · [`p06_the_leading_items.py`](p06_the_leading_items.py)*

Write the generator function `take_while(test, iterable)`. `test` is a
function of one argument. The generator yields the items of the iterable in
order, as long as `test(item)` is true. At the first item for which the
test is false the generator ends: it yields neither that item nor any item
after it, even one for which the test is true again.

The iterable may be an iterator without end, so the generator works one
item at a time. It calls `test` once for each item that it has asked for,
and it asks for no item after the first one that fails the test.

**Restrictions**

- Do not import anything.

```python
def take_while(test, iterable):
    """Yield the items of the iterable up to the first one that fails the test.

    >>> list(take_while(lambda x: x < 10, [1, 4, 9, 16, 25, 4, 1]))
    [1, 4, 9]
    >>> "".join(take_while(lambda c: c != " ", "two words"))
    'two'
    >>> list(take_while(lambda x: x % 2 == 0, [1, 2, 4]))
    []
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Taking Turns

*Standard · about 15 minutes · [`p07_taking_turns.py`](p07_taking_turns.py)*

Write the generator function `alternate(a, b)`. `a` and `b` are iterables.
The generator yields the first item of `a`, then the first item of `b`,
then the second item of `a`, then the second item of `b`, and so on. When
one of the two has no more items, the generator yields the items that are
left in the other one, in order, and then it ends.

Each of the two may be an iterator without end, and an item may be any
value, also `None`. The generator works one item at a time: when it has
yielded `m` items it has asked the two iterables together for no more than
`m + 1` items.

**Restrictions**

- Do not import anything.

```python
def alternate(a, b):
    """Yield the items of a and b in turns, and then what is left of the longer one.

    >>> list(alternate([1, 2, 3], "abc"))
    [1, 'a', 2, 'b', 3, 'c']
    >>> list(alternate("ab", [1, 2, 3, 4, 5]))
    ['a', 1, 'b', 2, 3, 4, 5]
    >>> list(alternate([1, 2, 3], []))
    [1, 2, 3]
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Chunks

*Standard · about 15 minutes · [`p08_chunks.py`](p08_chunks.py)*

Write the generator function `chunks(iterable, size)`. The generator cuts
the series of items into pieces of `size` items and yields each piece as a
list: the first `size` items, then the next `size` items, and so on. The
last list holds the items that are left, so it may be shorter. The
generator never yields an empty list.

`size` is an integer that is at least 1. Every list that the generator
yields is a new list.

The iterable may be an iterator without end. The generator asks for the
items of a piece only when that piece is wanted: when it has yielded `m`
lists it has asked the iterable for no more than `m * size + 1` items.

**Restrictions**

- Do not import anything.

```python
def chunks(iterable, size):
    """Yield lists of size items of the iterable; the last list may be shorter.

    >>> list(chunks([1, 2, 3, 4, 5, 6, 7], 3))
    [[1, 2, 3], [4, 5, 6], [7]]
    >>> list(chunks("abcdef", 2))
    [['a', 'b'], ['c', 'd'], ['e', 'f']]
    >>> pairs = chunks((k * k for k in range(10 ** 9)), 2)
    >>> next(pairs), next(pairs)
    ([0, 1], [4, 9])
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. Each Value Once

*Standard · about 12 minutes · [`p09_each_value_once.py`](p09_each_value_once.py)*

Write the generator function `distinct(iterable)`. The generator yields
the items of the iterable in the order in which they come, but it yields a
value only the first time that the value appears. Two items are the same
value if they are equal with `==`.

The items are numbers, strings, or tuples of them, so they can be put into
a set. A series may hold many thousands of different values: keep the
values that were seen in a set, where a search is fast, and not in a list.

The iterable may be an iterator without end. The generator works one item
at a time: it yields a new value as soon as it has seen it, and it asks
for the next item only when that is wanted.

**Restrictions**

- Do not import anything.

```python
def distinct(iterable):
    """Yield each value of the iterable the first time that it appears.

    >>> list(distinct([3, 1, 3, 2, 1, 3]))
    [3, 1, 2]
    >>> "".join(distinct("mississippi"))
    'misp'
    >>> remainders = distinct(k * k % 7 for k in range(10 ** 9))
    >>> next(remainders), next(remainders), next(remainders), next(remainders)
    (0, 1, 4, 2)
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: In Order?

*Standard · about 15 minutes · [`p10_find_and_fix_in_order.py`](p10_find_and_fix_in_order.py)*

`in_order(iterable)` is supposed to return `True` if the items of the
iterable come in increasing order: no item is smaller than the item before
it. Two equal neighbours are in order. With no item or with one item the
answer is `True`. The argument may be an iterator, so the function reads
the items with `next` and does not use an index.

```python
def in_order(iterable):
    it = iter(iterable)
    for a in it:
        b = next(it, a)
        if b < a:
            return False
    return True
```

The function has a bug. Do two things.

1. Bind the name `counterexample` to a list of at most six numbers for
   which `in_order` returns the wrong answer. For many lists the function
   is right, so choose with care.
2. Write `fixed_in_order(iterable)`, which returns the correct answer for
   every iterable, also for an iterator, which can be read only once. It
   stops at the first item that is smaller than the item before it: after
   that item it asks for no more items. So it also answers for an iterator
   without end, if the items of that iterator are not in order.

**Restrictions**

- Do not import anything.

```python
counterexample = [1, 2, 3, 4]


def fixed_in_order(iterable):
    """Return True if no item of the iterable is smaller than the item before it.

    >>> fixed_in_order([1, 2, 2, 5])
    True
    >>> fixed_in_order([1, 3, 2])
    False
    >>> fixed_in_order(iter("abcz"))
    True
    >>> fixed_in_order(k * (10 - k) for k in range(10 ** 9))
    False
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. Merge Sorted Iterators

*Intermediate · about 20 minutes · [`p11_merge_sorted_iterators.py`](p11_merge_sorted_iterators.py)*

Write the generator function `merge(a, b)`. `a` and `b` are iterables whose
items come in increasing order: no item is smaller than the item before
it. The generator yields all the items of both, in increasing order. An
item that appears several times is yielded that many times. When an item
of `a` and an item of `b` are equal, the item of `a` comes first.

Each of the two may be an iterator without end, so the generator may not
collect the items first. It keeps at most one item of each iterable that
it has not yielded yet: when it has yielded `m` items it has asked the two
iterables together for no more than `m + 2` items. When one iterable has
no more items, the items of the other one follow.

Plan before you write: what does the generator have to know to decide
which item comes next, and how does it notice that an iterator is
finished?

**Restrictions**

- Do not import anything.

```python
def merge(a, b):
    """Yield the items of two iterables in increasing order; each is in order already.

    >>> list(merge([1, 4, 6], [2, 3, 7, 9]))
    [1, 2, 3, 4, 6, 7, 9]
    >>> list(merge("acf", "bde"))
    ['a', 'b', 'c', 'd', 'e', 'f']
    >>> list(merge([1, 3, 3], [2, 3]))
    [1, 2, 3, 3, 3]
    >>> both = merge((3 * k for k in range(10 ** 9)), (5 * k for k in range(10 ** 9)))
    >>> [next(both) for _ in range(8)]
    [0, 0, 3, 5, 6, 9, 10, 12]
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. Runs, One at a Time

*Intermediate · about 20 minutes · [`p12_runs_one_at_a_time.py`](p12_runs_one_at_a_time.py)*

A *run* is a stretch of equal items that stand next to each other. The
series 1, 1, 2, 2, 2, 3 has three runs: two times 1, three times 2, and
one time 3.

Write the generator function `runs(iterable)`. For every run it yields a
tuple `(item, count)`: the first item of the run and the number of items
in the run. Two items belong to one run if they are equal with `==`. A
value that comes again later, after another value, starts a new run.

The items may be any values, also `None`. The iterable may be an iterator
without end, so the generator yields a run as soon as the run is over: at
that moment it has asked for the items of the run and for one more item,
and for nothing after that.

**Restrictions**

- Do not import anything.

```python
def runs(iterable):
    """Yield (item, count) for each run of equal neighbours in the iterable.

    >>> list(runs([1, 1, 2, 2, 2, 3]))
    [(1, 2), (2, 3), (3, 1)]
    >>> list(runs("aaabccaa"))
    [('a', 3), ('b', 1), ('c', 2), ('a', 2)]
    >>> tens = runs(k // 10 for k in range(10 ** 9))
    >>> next(tens), next(tens)
    ((0, 10), (1, 10))
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. A Sliding Window

*Intermediate · about 20 minutes · [`p13_a_sliding_window.py`](p13_a_sliding_window.py)*

Write the generator function `windows(iterable, size)`. A *window* is a
tuple of `size` items that stand next to each other in the iterable. The
generator yields every window, from left to right: the items at the
positions 0 to `size - 1`, then the items at the positions 1 to `size`,
and so on. Each window begins one position after the window before it.

If the iterable has fewer than `size` items, the generator yields nothing.
`size` is an integer that is at least 1.

The iterable may be an iterator without end, so the generator cannot index
it. It keeps the items of the current window and no others: when it has
yielded `m` windows it has asked the iterable for `m + size - 1` items.

**Restrictions**

- Do not import anything.

```python
def windows(iterable, size):
    """Yield every tuple of size neighbouring items of the iterable.

    >>> list(windows([1, 2, 3, 4, 5], 3))
    [(1, 2, 3), (2, 3, 4), (3, 4, 5)]
    >>> list(windows("abcd", 2))
    [('a', 'b'), ('b', 'c'), ('c', 'd')]
    >>> list(windows([1, 2], 3))
    []
    >>> [b - a for a, b in windows([1, 4, 9, 16, 25], 2)]
    [3, 5, 7, 9]
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. A Search Tree in Order

*Intermediate · about 20 minutes · [`p14_a_search_tree_in_order.py`](p14_a_search_tree_in_order.py)*

A *binary search tree* keeps numbers in nodes. Every node has a label and
at most two subtrees, `left` and `right`. All the labels in the left
subtree of a node are smaller than the label of the node, and all the
labels in its right subtree are larger. The classes `Node` and
`SearchTree` below build such a tree: `tree.add(x)` puts the number `x` at
its place, and `tree.root` is the top node, or `None` for an empty tree.

Write two methods of `SearchTree`. Both are generators.

- `__iter__` yields the numbers of the tree in increasing order. With this
  method a tree is an iterable, so `for x in tree`, `list(tree)`,
  `x in tree`, and `min(tree)` all work, and two loops can walk through
  one tree at the same time.
- `tree.between(low, high)` yields, in increasing order, the numbers `x`
  of the tree with `low <= x <= high`.

Both work one number at a time, and neither walks through parts of the
tree that it does not need. The tests count how often the attributes
`left` and `right` of the nodes are read, and they allow several times
what a careful walk needs. For example, a tree of 1023 numbers that is as
low as it can be has 10 levels, and a walk through all of it reads those
attributes 2046 times. In that tree `__iter__` may read them 100 times
before it has yielded its first five numbers, and `between` may read them
200 times for a range that holds six numbers.

Do not change `Node`, `__init__`, and `add`. Plan before you write: a
generator can call itself, and `yield from` hands on what the call yields.

**Restrictions**

- Do not import anything.

```python
class Node:
    """A node of a search tree: a label, and two subtrees that are nodes or None."""

    def __init__(self, label):
        self.label = label
        self.left = None
        self.right = None


# Define your helper functions here.


class SearchTree:
    """A set of numbers, kept in a binary search tree.

    >>> tree = SearchTree()
    >>> for x in [50, 30, 70, 20, 40, 60, 80]:
    ...     tree.add(x)
    >>> list(tree)
    [20, 30, 40, 50, 60, 70, 80]
    >>> 40 in tree, 45 in tree, min(tree)
    (True, False, 20)
    >>> list(tree.between(35, 70))
    [40, 50, 60, 70]
    >>> [(a, b) for a in tree for b in tree if a + b == 50]
    [(20, 30), (30, 20)]
    """

    def __init__(self):
        self.root = None

    def add(self, x):
        """Add the number x to the tree, unless the tree has it already."""
        if self.root is None:
            self.root = Node(x)
            return
        node = self.root
        while x != node.label:
            if x < node.label:
                if node.left is None:
                    node.left = Node(x)
                node = node.left
            else:
                if node.right is None:
                    node.right = Node(x)
                node = node.right

    def __iter__(self):
        """Yield the numbers of the tree in increasing order."""
        "*** YOUR CODE HERE ***"

    def between(self, low, high):
        """Yield the numbers x with low <= x <= high, in increasing order."""
        "*** YOUR CODE HERE ***"
```

---

## P15. The Same Fringe

*Challenging · about 30 minutes · [`p15_the_same_fringe.py`](p15_the_same_fringe.py)*

In this problem a *tree* is either a leaf, which is an integer, or an
iterable of trees: a list, a tuple, or an iterator such as a generator.
The *fringe* of a tree is the series of its leaves, read from left to
right. The trees `[1, [2, 3]]` and `[[1], [], [2], 3]` have different
shapes and the same fringe: 1, 2, 3. A tree that is a leaf has a fringe of
one leaf.

Write `same_fringe(a, b)`, which returns `True` if the two trees have the
same fringe, and `False` otherwise. Two fringes are the same if they have
the same number of leaves and the leaves at each position are equal.

A tree may be very large, and a tree that is an iterator may have no end.
So do not build the two fringes and compare them afterwards. Compare one
leaf of each tree at a time, and stop at the first position where the
fringes differ: the function asks neither tree for leaves after that
position. An iterator inside a tree can be read only once.

Plan before you write: which helper function turns a tree into something
that gives its leaves one at a time, and how do you notice that one fringe
ends before the other?

**Restrictions**

- Do not import anything.

```python
# Define your helper functions here.


def same_fringe(a, b):
    """Return True if the trees a and b have the same leaves in the same order.

    >>> same_fringe([1, [2, 3]], [[1], [], [2], 3])
    True
    >>> same_fringe([1, [2, 3]], [1, [3, 2]])
    False
    >>> same_fringe([1, 2], [1, 2, 3])
    False
    >>> same_fringe((k for k in range(10 ** 9)), [0, 1, [2, 30], 4])
    False
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. Two Readers of One Iterator

*Challenging · about 30 minutes · [`p16_two_readers_of_one_iterator.py`](p16_two_readers_of_one_iterator.py)*

An iterator gives its items once. Sometimes two parts of a program both
need all the items, and each wants to read at its own speed.

Write `split(iterable)`, which returns a tuple of two iterators. Each of
the two gives all the items of the iterable, in order, and the two are
read independently: one may be far ahead of the other, and either may be
read first.

The iterable may be an iterator, which can be read only once, and it may
have no end. So `split` asks it for an item only at the moment when one of
the two readers needs an item that was not asked for before. An item that
one reader has had and the other one has not must be kept until the other
one takes it. When the items come to an end, both readers end.

Every call of `split` makes two readers of its own. Plan before you write:
where do the items wait, and which names do the two readers share?

**Restrictions**

- Do not import anything.

```python
def split(iterable):
    """Return two iterators that each give all the items of the iterable.

    >>> fast, slow = split(iter("abcd"))
    >>> next(fast), next(fast), next(fast)
    ('a', 'b', 'c')
    >>> next(slow)
    'a'
    >>> list(fast), list(slow)
    (['d'], ['b', 'c', 'd'])
    >>> behind, ahead = split(k * k for k in range(10 ** 9))
    >>> next(ahead)
    0
    >>> [next(ahead) - next(behind) for _ in range(5)]
    [1, 3, 5, 7, 9]
    """
    "*** YOUR CODE HERE ***"
```

---

## P17. Write the Tests: Splitting at a Separator

*Standard · about 12 minutes · [`p17_write_the_tests_splitting_at_a_separator.py`](p17_write_the_tests_splitting_at_a_separator.py)*

Somebody has written a generator function `split_at(iterable, separator)`.
It should cut the series of items into pieces. Every item that is equal to
`separator` ends a piece and begins the next one, and it belongs to no
piece. The generator yields each piece as a list of its items, in order.
So `split_at([1, 0, 2, 3], 0)` yields `[1]` and then `[2, 3]`.

A series with `k` separators has `k + 1` pieces. A piece is empty if
nothing stands before the first separator, between two separators, or
after the last one, and the generator yields an empty list for it. A
series without a separator is one piece.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect([1, 0, 2, 3], 0, [[1], [2, 3]])` says: "for the series 1, 0, 2, 3
and the separator 0, the right pieces are `[1]` and `[2, 3]`". You write
the series as a list. The hidden tests hand an iterator over a copy of
your list to the function, and they make a list of what it yields. Write
your tests in the body of `my_tests`, at most 5 of them.

The hidden tests try your tests on several versions of `split_at`. All of
them are wrong: each yields wrong pieces, or stops with an error, for at
least one series. Your tests *catch* a wrong version if one of them asks
for a series for which the version is wrong. You earn points for every
wrong version that your tests catch.

So do not ask which series are typical. Ask where somebody who writes this
generator could make a mistake. Think of the places where a separator can
stand, of how many separators there are, and of the values of the items
and of the separator. Then put your tests there.

- The first argument of `expect` is a list of at most 8 items, and each
  item is an integer or `None`. The second argument is an integer. The
  third argument is a list of the right pieces. A test that expects a
  wrong result catches nothing and costs points: it would reject a
  function that is right.
- Only your first 5 tests count. Of two tests with the same series and
  the same separator, only the first counts.

```python
def expect(items, separator, pieces):
    """Say that split_at(items, separator) should yield pieces. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect([1, 0, 2, 3], 0, [[1], [2, 3]])
    [1, 0, 2, 3] cut at 0 should give [[1], [2, 3]]
    >>> expect([4, 5, 0, 6], 0, [[4, 5], [6]])
    [4, 5, 0, 6] cut at 0 should give [[4, 5], [6]]
    """
    print(items, "cut at", separator, "should give", pieces)


def my_tests():
    """Test split_at: call expect once for each test, at most 5 times."""
    "*** YOUR CODE HERE ***"
```

---

## P18. Read and Rewrite: A Lazy Puzzle

*Intermediate · about 20 minutes · [`p18_read_and_rewrite_a_lazy_puzzle.py`](p18_read_and_rewrite_a_lazy_puzzle.py)*

The file below defines a function `puzzle`. It is correct, but neither its
name nor its docstring says what it computes. Its argument is a list of
integers, and it builds its whole result as a list.

Read it first. Trace `puzzle([3, 1, 4, 1])` by hand. Then say in one
sentence which item comes last in the result, and in one more sentence in
which order the other items come.

Then write the generator function `lazy_puzzle(iterable)`. It yields the
items of the list that `puzzle` returns for the same items, one after the
other: `list(lazy_puzzle(iterable))` is equal to `puzzle(list(iterable))`.

The generator is lazy. The iterable may be an iterator, and it may be a
series without end. The generator asks for the next item only when it
needs that item: when it has yielded `m` items, it has asked the iterable
for no more than `m + 1` items. So a list of all the items is no way to
begin. Decide first what the generator must remember between one `yield`
and the next.

The items are integers, and the series may be long.

**Restrictions**

- Do not use `puzzle`.
- Do not use recursion; no function may call itself.
- Do not import anything.

```python
def puzzle(items):
    """Return a list that is made of the items of the list items.

    >>> puzzle([3, 1, 4, 1, 5, 9, 2, 6])
    [1, 3, 1, 4, 5, 2, 6, 9]
    >>> puzzle([2, 7, 1])
    [2, 1, 7]
    """
    if len(items) < 2:
        return list(items)
    if items[0] <= items[1]:
        return [items[0]] + puzzle(items[1:])
    return [items[1]] + puzzle([items[0]] + items[2:])


def lazy_puzzle(iterable):
    """Yield the items of puzzle(list(iterable)), one after the other.

    >>> list(lazy_puzzle([3, 1, 4, 1, 5, 9, 2, 6]))
    [1, 3, 1, 4, 5, 2, 6, 9]
    >>> reader = lazy_puzzle(7 * k % 10 + 1 for k in range(10 ** 9))
    >>> next(reader), next(reader), next(reader), next(reader)
    (1, 5, 2, 8)
    """
    "*** YOUR CODE HERE ***"
```

---

## P19. Read and Extend: A Pipeline for Text

*Intermediate · about 25 minutes · [`p19_read_and_extend_a_pipeline_for_text.py`](p19_read_and_extend_a_pipeline_for_text.py)*

The program below lays out a text. It takes a series of strings, finds the
words and the paragraphs in them, fills lines of a given width with the
words, and sets the lines in one of four styles, or side by side with
other lines. Every stage is a generator that asks the stage before it for
what it needs, so the series of strings may be an iterator, and it may
have no end.

One stage in the middle is missing: `lines_of(texts, width)`, which fills
the lines. Read the program, and write that stage. The stages before it
decide what it receives, and the stages after it use what it yields.

- `lines_of` takes its tokens from `pieces(texts, width)`. Every token
  that is not `BREAK` is a word here.
- It yields the lines, as strings. A line holds as many of the next words
  as fit into `width` characters. One space stands between two words of a
  line, and no space stands at the beginning or at the end of a line.
- Where a paragraph ends, its last line ends too. Before the first line
  of the next paragraph, the generator yields one empty string.
- The generator is lazy: to know that a line is complete, it needs one
  token after the line at most. Let `n` be the number of words in the
  strings that it has yielded so far, and one more for each empty string
  among them. Then it has asked for no more than `n + 1` tokens.

`texts` is an iterable of strings that hold letters, digits, and spaces,
and nothing else. `width` is an integer that is at least 1. Some hidden
tests put another generator in the place of `pieces`. It yields tokens of
the same kind, and the tests count the tokens that it hands over.

**Restrictions**

- Your solution must use `pieces`.
- Do not import anything.

```python
BREAK = ""     # the token between two paragraphs; no word is empty


def tokens(texts):
    """Yield the words of the strings of texts, and BREAK between two
    paragraphs. A string without a word ends a paragraph. (Given.)"""
    begun = False
    ended = False
    for text in texts:
        words = text.split()
        if not words:
            ended = begun
        for word in words:
            if ended:
                yield BREAK
                ended = False
            yield word
            begun = True


def pieces(texts, width):
    """Yield the tokens of texts. A word of more than width characters is
    cut into pieces of width characters and a rest. (Given.)"""
    for token in tokens(texts):
        while len(token) > width:
            yield token[:width]
            token = token[width:]
        yield token


def lines_of(texts, width):
    """Yield the lines of the text: strings of at most width characters.

    >>> list(lines_of(["to be or not to be"], 8))
    ['to be or', 'not to', 'be']
    >>> list(lines_of(["to be or", "", "not to be"], 7))
    ['to be', 'or', '', 'not to', 'be']
    >>> list(layout(["to be or not to be"], 8, "right"))
    ['to be or', '  not to', '      be']
    >>> list(layout(["to be or not to be"], 9, "full"))
    ['to  be or', 'not to be']
    >>> list(beside(lines_of(["to be"], 5), lines_of(["or not to be"], 6), 5))
    ['to be | or not', '      | to be']
    """
    "*** YOUR CODE HERE ***"


def stretched(words, width):
    """Return a line of width characters that holds the words. The spaces
    are shared out between the words, and the gaps on the left get those
    that are left over. (Given.)"""
    gaps = len(words) - 1
    spaces = width - sum([len(word) for word in words])
    line = words[0]
    for k in range(1, len(words)):
        if k <= spaces % gaps:
            line = line + " "
        line = line + " " * (spaces // gaps) + words[k]
    return line


def justified(lines, width):
    """Yield the lines, each stretched to width characters. An empty line,
    a line of one word, and the last line of a paragraph stay as they are.
    (Given.)"""
    done = ["no line is left"]
    reader = iter(lines)
    line = next(reader, done)
    while line is not done:
        after = next(reader, done)
        words = line.split()
        if after is done or after == "" or len(words) < 2:
            yield line
        else:
            yield stretched(words, width)
        line = after


def shifted(line, spaces):
    """Return the line with spaces in front of it. An empty line stays
    empty. (Given.)"""
    if line == "":
        return line
    return " " * spaces + line


def layout(texts, width, style):
    """Yield the lines of the text in one of the styles "left", "full",
    "centre", and "right". (Given.)"""
    lines = lines_of(texts, width)
    if style == "full":
        lines = justified(lines, width)
    for line in lines:
        if style == "centre":
            yield shifted(line, (width - len(line)) // 2)
        elif style == "right":
            yield shifted(line, width - len(line))
        else:
            yield line


def beside(left, right, width):
    """Yield the lines of left and the lines of right side by side. A line
    of left is filled with spaces to width characters; then come a bar and
    the line of right. (Given.)"""
    done = ["no line is left"]
    left, right = iter(left), iter(right)
    a, b = next(left, done), next(right, done)
    while a is not done or b is not done:
        if a is done:
            a = ""
        if b is done:
            b = ""
        yield a + " " * (width - len(a)) + " | " + b
        a, b = next(left, done), next(right, done)
```
