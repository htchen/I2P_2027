# Week 8 Practice — Tree Recursion

16 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_pascals_triangle.py
   ```

   No output means that every example passed. Add `-v` to see each example.

Some starter files import from [`sicp.py`](sicp.py), the small library of the course. The file is in this folder; keep it next to the starter files.

The examples are only examples. The online judge runs more tests in four groups: basic inputs, general cases, edge cases, and advanced cases (larger inputs or efficiency).

Three rules hold for every problem, here and in the examinations:

- A function *returns* its result. It prints nothing, unless the problem asks for output.
- The type of a result matters: `4` and `4.0` are different results.
- **Restrictions** are part of the problem. A solution that breaks one receives no credit, even if its results are correct.

## Problems

| # | Problem | Level | Minutes | File |
|---|---------|-------|---------|------|
| 1 | [Pascal's Triangle](#p01-pascals-triangle) | Fundamental | 7 | [`p01_pascals_triangle.py`](p01_pascals_triangle.py) |
| 2 | [Paving a Path](#p02-paving-a-path) | Fundamental | 7 | [`p02_paving_a_path.py`](p02_paving_a_path.py) |
| 3 | [Reading a Tree](#p03-reading-a-tree) | Fundamental | 8 | [`p03_reading_a_tree.py`](p03_reading_a_tree.py) |
| 4 | [Factor Trees](#p04-factor-trees) | Fundamental | 8 | [`p04_factor_trees.py`](p04_factor_trees.py) |
| 5 | [Fix the Dice Count](#p05-fix-the-dice-count) | Fundamental | 8 | [`p05_fix_the_dice_count.py`](p05_fix_the_dice_count.py) |
| 6 | [Climbing with Any Steps](#p06-climbing-with-any-steps) | Standard | 12 | [`p06_climbing_with_any_steps.py`](p06_climbing_with_any_steps.py) |
| 7 | [Choosing k Items](#p07-choosing-k-items) | Standard | 12 | [`p07_choosing_k_items.py`](p07_choosing_k_items.py) |
| 8 | [Trees of Arithmetic](#p08-trees-of-arithmetic) | Standard | 12 | [`p08_trees_of_arithmetic.py`](p08_trees_of_arithmetic.py) |
| 9 | [Deep Reverse](#p09-deep-reverse) | Standard | 12 | [`p09_deep_reverse.py`](p09_deep_reverse.py) |
| 10 | [Find and Fix: The Fewest Coins](#p10-find-and-fix-the-fewest-coins) | Standard | 15 | [`p10_find_and_fix_the_fewest_coins.py`](p10_find_and_fix_the_fewest_coins.py) |
| 11 | [Binary Mobiles](#p11-binary-mobiles) | Intermediate | 18 | [`p11_binary_mobiles.py`](p11_binary_mobiles.py) |
| 12 | [Packing a Bag](#p12-packing-a-bag) | Intermediate | 18 | [`p12_packing_a_bag.py`](p12_packing_a_bag.py) |
| 13 | [Level by Level](#p13-level-by-level) | Intermediate | 18 | [`p13_level_by_level.py`](p13_level_by_level.py) |
| 14 | [Balanced Parentheses](#p14-balanced-parentheses) | Intermediate | 20 | [`p14_balanced_parentheses.py`](p14_balanced_parentheses.py) |
| 15 | [Hanoi with Adjacent Pegs](#p15-hanoi-with-adjacent-pegs) | Challenging | 25 | [`p15_hanoi_with_adjacent_pegs.py`](p15_hanoi_with_adjacent_pegs.py) |
| 16 | [Every Tree with n Nodes](#p16-every-tree-with-n-nodes) | Challenging | 30 | [`p16_every_tree_with_n_nodes.py`](p16_every_tree_with_n_nodes.py) |

---

## P01. Pascal's Triangle

*Fundamental · about 7 minutes · [`p01_pascals_triangle.py`](p01_pascals_triangle.py)*

Pascal's triangle begins like this:

```text
row 0:          1
row 1:        1   1
row 2:      1   2   1
row 3:    1   3   3   1
row 4:  1   4   6   4   1
```

The numbers at the two ends of a row are 1. Every other number is the sum
of the two numbers above it: the 6 in row 4 is 3 + 3.

Write two functions. Rows and columns are counted from 0, and a column is
a position in its row, counted from the left.

- `pascal(row, column)` returns the number in the given row and column.
  `row` and `column` are integers with 0 <= `column` <= `row`. Compute the
  number with a tree-recursive process, from the rule above.
- `pascal_row(row)` returns the list of the numbers of the given row.

The hidden tests use rows up to 16.

**Restrictions**

- Your solution must be recursive.
- Do not import anything.

```python
def pascal(row, column):
    """Return the number in the given row and column of Pascal's triangle.

    >>> pascal(4, 2)
    6
    >>> pascal(3, 1)
    3
    >>> pascal(5, 0)
    1
    """
    "*** YOUR CODE HERE ***"


def pascal_row(row):
    """Return the list of the numbers of the given row of Pascal's triangle.

    >>> pascal_row(4)
    [1, 4, 6, 4, 1]
    >>> pascal_row(0)
    [1]
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Paving a Path

*Fundamental · about 7 minutes · [`p02_paving_a_path.py`](p02_paving_a_path.py)*

A garden path is 1 stone wide and `n` units long. It is paved from one end
to the other with stones of three kinds:

- a red stone, which is 1 unit long,
- a grey stone, which is 1 unit long,
- a long stone, which is 2 units long.

There are as many stones of each kind as the path needs. Two pavings are
different if, somewhere along the path, they have stones of different
kinds. A path of length 2 can be paved in 5 ways: red red, red grey,
grey red, grey grey, and long.

Write `count_pavings(n)`, which returns the number of ways to pave a path
of length `n`. `n` is a non-negative integer. A path of length 0 is paved
in one way: with no stones at all.

Design the recursion by the first stone of the path: say what the cases
are, and what is left to pave in each of them. The hidden tests use paths
up to length 12.

**Restrictions**

- Your solution must be recursive.
- Do not use loops or comprehensions.

```python
def count_pavings(n):
    """Return the number of ways to pave a path of length n.

    >>> count_pavings(1)
    2
    >>> count_pavings(2)
    5
    >>> count_pavings(3)
    12
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. Reading a Tree

*Fundamental · about 8 minutes · [`p03_reading_a_tree.py`](p03_reading_a_tree.py)*

Write three functions that read a tree. A tree has a label and a list of
branches, and every branch is a tree. Take the trees apart with `label`,
`branches`, and `is_leaf` from the module `sicp`.

- `largest_label(t)` returns the largest label of the tree `t`, whose
  labels are numbers.
- `count_label(t, x)` returns the number of nodes of the tree `t` whose
  label is equal to `x`.
- `all_labels(t)` returns the list of all labels of the tree `t`: first
  the label of `t` itself, then all labels of its first branch, then all
  labels of its second branch, and so on.

The trees of the hidden tests have at most 300 nodes, and no leaf is more
than 150 steps below the root.

**Restrictions**

- Your solution must be recursive.

```python
from sicp import tree, label, branches, is_leaf


def largest_label(t):
    """Return the largest label of the tree of numbers t.

    >>> largest_label(tree(3, [tree(1), tree(7, [tree(5)])]))
    7
    >>> largest_label(tree(-2))
    -2
    """
    "*** YOUR CODE HERE ***"


def count_label(t, x):
    """Return the number of nodes of the tree t whose label is equal to x.

    >>> count_label(tree(1, [tree(2), tree(1, [tree(1)])]), 1)
    3
    >>> count_label(tree(1, [tree(2)]), 5)
    0
    """
    "*** YOUR CODE HERE ***"


def all_labels(t):
    """Return the list of all labels of the tree t, the label of t first.

    >>> all_labels(tree(3, [tree(1), tree(7, [tree(5)])]))
    [3, 1, 7, 5]
    >>> all_labels(tree("a"))
    ['a']
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. Factor Trees

*Fundamental · about 8 minutes · [`p04_factor_trees.py`](p04_factor_trees.py)*

A *factor tree* shows how an integer breaks into prime numbers. The factor
tree of a prime number is a leaf with that number as its label. The factor
tree of any other integer `n` has the label `n` and two branches: the
factor tree of `d`, the smallest divisor of `n` that is greater than 1, and
then the factor tree of `n // d`. This is the factor tree of 60, with every
branch below its tree and two spaces further to the right:

```text
60
  2
  30
    2
    15
      3
      5
```

Write two functions. `n` is an integer and at least 2.

- `factor_tree(n)` returns the factor tree of `n`. Build it with `tree`
  from the module `sicp`.
- `prime_factors(n)` returns the list of the labels of the leaves of the
  factor tree of `n`, from left to right. These are the prime factors of
  `n`, in increasing order: `[2, 2, 3, 5]` for 60.

The function `smallest_divisor` is given.

**Restrictions**

- Your solution must be recursive.

```python
from sicp import tree, label, branches, is_leaf


def smallest_divisor(n):
    """Return the smallest divisor of n that is greater than 1, for n >= 2.

    >>> smallest_divisor(15)
    3
    >>> smallest_divisor(13)
    13
    """
    d = 2
    while d * d <= n:
        if n % d == 0:
            return d
        d = d + 1
    return n


def factor_tree(n):
    """Return the factor tree of the integer n, which is at least 2.

    >>> factor_tree(7)
    tree(7)
    >>> factor_tree(12)
    tree(12, [tree(2), tree(6, [tree(2), tree(3)])])
    >>> label(factor_tree(60))
    60
    """
    "*** YOUR CODE HERE ***"


def prime_factors(n):
    """Return the list of the prime factors of n, in increasing order.

    >>> prime_factors(60)
    [2, 2, 3, 5]
    >>> prime_factors(7)
    [7]
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
```

---

## P05. Fix the Dice Count

*Fundamental · about 8 minutes · [`p05_fix_the_dice_count.py`](p05_fix_the_dice_count.py)*

`count_rolls(total, dice)` should return the number of ways in which
`dice` dice, rolled one after another, can show numbers that add up to
`total`. Every die shows a number from 1 to 6, and two ways are different
if some die shows different numbers in them. Two dice add up to 3 in two
ways: 1 then 2, and 2 then 1.

`total` and `dice` are non-negative integers. With no dice at all, the
total 0 is reached in one way, and no other total can be reached.

For some arguments the function below returns a number that is too large.
Find the mistake and repair it.

**Restrictions**

- Your solution must be recursive.

```python
def count_rolls(total, dice):
    """Return the number of ways in which the given number of dice add up to total.

    >>> count_rolls(3, 2)
    2
    >>> count_rolls(7, 2)
    6
    >>> count_rolls(4, 1)
    1
    """
    if total == 0:
        return 1
    if total < 0 or dice == 0:
        return 0
    return sum([count_rolls(total - face, dice - 1) for face in range(1, 7)])
```

---

## P06. Climbing with Any Steps

*Standard · about 12 minutes · [`p06_climbing_with_any_steps.py`](p06_climbing_with_any_steps.py)*

A staircase has `n` steps. With one move you climb a number of steps that
is in the tuple `steps`, for example 1 or 3 steps for `(1, 3)`. Two ways to
climb the staircase are different if their moves differ somewhere, so the
order of the moves matters: 1 then 3 is another way than 3 then 1.

Write two functions. `n` is a non-negative integer, and `steps` is a tuple
of different positive integers, in any order.

- `count_climbs(n, steps)` returns the number of ways to climb exactly `n`
  steps.
- `climbs(n, steps)` returns the list of all these ways. A way is the list
  of its moves. The ways that begin with `steps[0]` come first, then the
  ways that begin with `steps[1]`, and so on; the ways that begin with the
  same move are ordered by the rest of their moves, by the same rule.

A staircase of 0 steps is climbed in one way: with no moves. The hidden
tests of `count_climbs` have answers up to 6000, and the hidden tests of
`climbs` have at most 400 ways.

**Restrictions**

- Your solution must be recursive.

```python
def count_climbs(n, steps):
    """Return the number of ways to climb n steps with moves from the tuple steps.

    >>> count_climbs(4, (1, 3))
    3
    >>> count_climbs(5, (1, 2))
    8
    >>> count_climbs(7, (3,))
    0
    """
    "*** YOUR CODE HERE ***"


def climbs(n, steps):
    """Return the list of all ways to climb n steps with moves from the tuple steps.

    >>> climbs(4, (1, 3))
    [[1, 1, 1, 1], [1, 3], [3, 1]]
    >>> climbs(4, (3, 1))
    [[3, 1], [1, 3], [1, 1, 1, 1]]
    >>> climbs(5, (3,))
    []
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Choosing k Items

*Standard · about 12 minutes · [`p07_choosing_k_items.py`](p07_choosing_k_items.py)*

Write `choose(s, k)`, which returns the list of all ways to choose `k`
items of the list `s`. A way is the list of the chosen items, in the order
that they have in `s`.

`s` is a list, no two items of which are equal, and `k` is a non-negative
integer. The ways that contain the first item of `s` come first; among
them, and among the others, the ways are ordered by the same rule, applied
to the rest of `s`. There is one way to choose no items, and there is no
way to choose more items than `s` has.

Do not change the list `s`. The lists of the hidden tests have at most 14
items.

**Restrictions**

- Your solution must be recursive.
- Do not import anything.

```python
def choose(s, k):
    """Return the list of all ways to choose k items of the list s.

    >>> choose([1, 2, 3, 4], 2)
    [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    >>> choose(["a", "b", "c"], 3)
    [['a', 'b', 'c']]
    >>> choose([1, 2, 3], 0)
    [[]]
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Trees of Arithmetic

*Standard · about 12 minutes · [`p08_trees_of_arithmetic.py`](p08_trees_of_arithmetic.py)*

An arithmetic expression can be stored as a tree. A number is a leaf with
the number as its label. A sum or a product is a tree with the label `"+"`
or `"*"`, and its branches are the expressions that are added or
multiplied. A tree with the label `"+"` or `"*"` has at least one branch.
The tree

```python
tree("+", [tree(1), tree("*", [tree(2), tree(3)]), tree(4)])
```

stands for 1 + 2 * 3 + 4. In Lisp the same expression is written
`(+ 1 (* 2 3) 4)`: the operator comes first, and it may have any number of
operands.

Write two functions.

- `evaluate(t)` returns the value of the expression that the tree `t`
  stands for, which is 11 for the tree above.
- `as_lisp(t)` returns the expression in Lisp notation, as a string. A
  number is written as `str` writes it. A sum or a product is written as
  an opening parenthesis, the operator, the operands, and a closing
  parenthesis, with one space before every operand.

The trees of the hidden tests have at most 300 nodes, and no leaf is more
than 100 steps below the root.

**Restrictions**

- Your solution must be recursive.
- Do not use `eval`.
- Do not use `exec`.

```python
from sicp import tree, label, branches, is_leaf


def evaluate(t):
    """Return the value of the expression that the tree t stands for.

    >>> evaluate(tree("+", [tree(1), tree("*", [tree(2), tree(3)]), tree(4)]))
    11
    >>> evaluate(tree("*", [tree(2), tree("+", [tree(3), tree(4)])]))
    14
    >>> evaluate(tree(7))
    7
    """
    "*** YOUR CODE HERE ***"


def as_lisp(t):
    """Return the expression that the tree t stands for, in Lisp notation.

    >>> as_lisp(tree("+", [tree(1), tree("*", [tree(2), tree(3)]), tree(4)]))
    '(+ 1 (* 2 3) 4)'
    >>> as_lisp(tree(7))
    '7'
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. Deep Reverse

*Standard · about 12 minutes · [`p09_deep_reverse.py`](p09_deep_reverse.py)*

The items of a *nested list* are atoms and nested lists. An atom is a
value that is not a list: here, a number or a string. In Lisp notation,
`((1 2) 3 (4 (5 6)))` is a nested list of three items.

Write `deep_reverse(x)`, which returns a nested list like the nested list
`x` with the items in reverse order, at every level: the items of `x` are
reversed, the items of every list among them are reversed, and so on.

```text
(1 2 3)               ->  (3 2 1)
((1 2) (3 4))         ->  ((4 3) (2 1))
((1 2) 3 (4 (5 6)))   ->  (((6 5) 4) 3 (2 1))
```

The lists are linked lists of the module `sicp`: take them apart with
`first`, `rest`, `is_nil`, and `is_pair`, and build the result with `pair`
and `nil`. Do not change `x`: the result is a new list. The examples build
their lists with `llist` and display them with `show`; your own code may
not use `llist`.

The lists of the hidden tests have at most 300 items each, and no list is
nested more than 100 deep.

**Restrictions**

- Work on linked lists with `pair`, `first`, `rest`, `nil`, and `is_nil`: no Python lists, no indexing or slicing, no `for` and no comprehensions, and no `llist` or `to_list`.
- Your solution must be recursive.

```python
from sicp import pair, first, rest, nil, is_nil, is_pair


def deep_reverse(x):
    """Return the nested list x with the items reversed at every level.

    >>> from sicp import llist, show
    >>> show(deep_reverse(llist(1, 2, 3)))
    '(3 2 1)'
    >>> show(deep_reverse(llist(llist(1, 2), llist(3, 4))))
    '((4 3) (2 1))'
    >>> show(deep_reverse(llist(llist(1, 2), 3, llist(4, llist(5, 6)))))
    '(((6 5) 4) 3 (2 1))'
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
```

---

## P10. Find and Fix: The Fewest Coins

*Standard · about 15 minutes · [`p10_find_and_fix_the_fewest_coins.py`](p10_find_and_fix_the_fewest_coins.py)*

`fewest_coins(amount, coins)` is supposed to return the smallest number of
coins that pay `amount` exactly. `amount` is a non-negative integer.
`coins` is a tuple with the kinds of coins: different positive integers in
decreasing order, the last of which is 1, so that every amount can be
paid. There are as many coins of each kind as are needed.

```python
def fewest_coins(amount, coins):
    if amount == 0:
        return 0
    if coins[0] > amount:
        return fewest_coins(amount, coins[1:])
    return 1 + fewest_coins(amount - coins[0], coins)
```

The function always takes the largest coin that fits. With the coins
`(50, 10, 5, 1)` that gives the right answer for every amount, but with
other kinds of coins it does not. Do two things.

1. Bind the name `counterexample` to a tuple `(amount, coins)` for which
   `fewest_coins` returns the wrong answer. `amount` is at most 100, and
   `coins` has at most 5 kinds and follows the rules above.
2. Write `fixed_fewest_coins(amount, coins)`, which returns the correct
   answer for every amount and every tuple of coins that follows the rules.

A recursion that counts adds the results of its cases. A recursion that
looks for the best possibility takes the smallest of them, or the largest.

The hidden tests use amounts up to 20, and amounts up to 100 with coins of
which only the 1 is smaller than 20.

**Restrictions**

- Your solution must be recursive.

```python
counterexample = (30, (25, 10, 5, 1))


def fixed_fewest_coins(amount, coins):
    """Return the smallest number of coins of the given kinds that pay amount.

    >>> fixed_fewest_coins(30, (25, 10, 5, 1))
    2
    >>> fixed_fewest_coins(7, (5, 2, 1))
    2
    >>> fixed_fewest_coins(0, (5, 1))
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. Binary Mobiles

*Intermediate · about 18 minutes · [`p11_binary_mobiles.py`](p11_binary_mobiles.py)*

A *binary mobile* has two branches, a left one and a right one. A branch is
a rod of a certain length, and from its end hangs either a weight, which is
a number, or another mobile.

The data type is given below. `mobile(left, right)` builds a mobile from
two branches, and `left_branch` and `right_branch` return them.
`branch(length, structure)` builds a branch, and `branch_length` and
`branch_structure` return its parts; the structure is a weight or a
mobile. `is_mobile(structure)` tells the two kinds of structure apart.

Write two functions above this barrier. The lengths and the weights are
positive integers.

- `total_weight(m)` returns the sum of all the weights that hang in the
  mobile `m`, however deep.
- `is_balanced(m)` returns `True` if the mobile `m` is balanced, and
  `False` otherwise. A mobile is balanced if its two branches pull with the
  same force, and every mobile that hangs in it is balanced as well. The
  force of a branch is its length times the total weight that hangs from
  it.

Plan before you write: both functions need to know what hangs from a
branch, and that is a weight or a mobile.

Some of the hidden tests replace the seven given functions by functions
that store mobiles and branches in another way, and then call your two
functions. The mobiles of the hidden tests have at most 300 weights, and no
weight hangs more than 60 mobiles deep.

**Restrictions**

- Respect the abstraction barrier: only `mobile`, `left_branch`, `right_branch`, `branch`, `branch_length`, `branch_structure`, and `is_mobile` may use `pair`, `first`, `rest`, or `is_pair`.

```python
from sicp import pair, first, rest, is_pair


def mobile(left, right):
    """Return the mobile with the branches left and right."""
    return pair(left, right)


def left_branch(m):
    """Return the left branch of the mobile m."""
    return first(m)


def right_branch(m):
    """Return the right branch of the mobile m."""
    return rest(m)


def branch(length, structure):
    """Return a branch of the given length, from which the structure hangs.
    The structure is a weight or a mobile."""
    return pair(length, structure)


def branch_length(b):
    """Return the length of the branch b."""
    return first(b)


def branch_structure(b):
    """Return what hangs from the branch b: a weight or a mobile."""
    return rest(b)


def is_mobile(structure):
    """Return True if the structure is a mobile, and False if it is a weight."""
    return is_pair(structure)


def total_weight(m):
    """Return the sum of all the weights that hang in the mobile m.

    >>> small = mobile(branch(2, 3), branch(3, 2))
    >>> total_weight(small)
    5
    >>> total_weight(mobile(branch(4, small), branch(2, 10)))
    15
    """
    "*** YOUR CODE HERE ***"


def is_balanced(m):
    """Return True if the mobile m is balanced.

    >>> small = mobile(branch(2, 3), branch(3, 2))
    >>> is_balanced(small)
    True
    >>> is_balanced(mobile(branch(4, small), branch(2, 10)))
    True
    >>> is_balanced(mobile(branch(1, small), branch(1, 6)))
    False
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
```

---

## P12. Packing a Bag

*Intermediate · about 18 minutes · [`p12_packing_a_bag.py`](p12_packing_a_bag.py)*

A bag carries a total weight of at most `limit`. The things that may go
into it are in the tuple `items`: an item is a tuple `(weight, value)` of
two positive integers. Every item is there once, so it is either packed or
left behind.

Write `best_value(limit, items)`, which returns the largest total value
that a bag with the given limit can hold. `limit` is a non-negative
integer. A bag that holds nothing has the value 0.

No simple rule finds the answer: not "the most valuable items first", and
not "the lightest items first". Look at every possibility with a tree
recursion: the first item is packed, or it is left behind. A recursion
that counts adds the results of its cases; this one takes the larger of
them.

The hidden tests have at most 12 items.

**Restrictions**

- Your solution must be recursive.
- Do not import anything.

```python
def best_value(limit, items):
    """Return the largest total value of items whose total weight is at most limit.

    >>> best_value(10, ((6, 30), (5, 20), (5, 20)))
    40
    >>> best_value(7, ((1, 1), (3, 4), (4, 5), (5, 7)))
    9
    >>> best_value(4, ((5, 10),))
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. Level by Level

*Intermediate · about 18 minutes · [`p13_level_by_level.py`](p13_level_by_level.py)*

The *depth* of a node of a tree is the number of steps from the root down
to it: the root has the depth 0, the roots of its branches have the depth
1, and so on. This tree, with every branch below its tree and two spaces
further to the right, has nodes of the depths 0, 1, and 2:

```text
3
  1
    4
  2
    5
    9
  6
```

Write two functions.

- `labels_at(t, depth)` returns the list of the labels of the nodes of the
  tree `t` that have the given depth, from left to right. `depth` is a
  non-negative integer; if no node is that deep, the result is the empty
  list. For the tree above, the depth 2 gives `[4, 5, 9]`.
- `levels(t)` returns the list of these lists for the depths 0, 1, 2, and
  so on, down to the lowest node of the tree. For the tree above, that is
  `[[3], [1, 2, 6], [4, 5, 9]]`.

Plan before you write: `levels` is short when it uses `labels_at` and a
function of the lecture.

The trees of the hidden tests have at most 300 nodes, and no node is deeper
than 100.

**Restrictions**

- Your solution must be recursive.

```python
from sicp import tree, label, branches, is_leaf


def labels_at(t, depth):
    """Return the list of the labels of the nodes of t that have the given depth.

    >>> t = tree(3, [tree(1, [tree(4)]), tree(2, [tree(5), tree(9)]), tree(6)])
    >>> labels_at(t, 0)
    [3]
    >>> labels_at(t, 2)
    [4, 5, 9]
    >>> labels_at(t, 3)
    []
    """
    "*** YOUR CODE HERE ***"


def levels(t):
    """Return the list of the lists of labels of t at the depths 0, 1, 2, ...

    >>> t = tree(3, [tree(1, [tree(4)]), tree(2, [tree(5), tree(9)]), tree(6)])
    >>> levels(t)
    [[3], [1, 2, 6], [4, 5, 9]]
    >>> levels(tree(7))
    [[7]]
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
```

---

## P14. Balanced Parentheses

*Intermediate · about 20 minutes · [`p14_balanced_parentheses.py`](p14_balanced_parentheses.py)*

A string of parentheses is *balanced* if every `(` is closed by a `)`
after it, and every `)` closes a `(` before it. So `(()())` and `()(())`
are balanced, and `())(` and `(()` are not. A way to check: read the string
from left to right and count the parentheses that are open; the count
never falls below 0, and it is 0 at the end.

Write `balanced(n)`, which returns the list of all balanced strings with
`n` opening and `n` closing parentheses. `n` is a non-negative integer.
The strings are in increasing order, the order in which `sorted` puts
strings: `(` comes before `)`.

Plan before you write. A recursion needs to know more than `n`: build the
strings from left to right, and let a helper function know how many
parentheses of each kind are still to be written. Which parenthesis may
come next?

The hidden tests use `n` up to 6, for which there are 132 strings.

**Restrictions**

- Your solution must be recursive.
- Do not import anything.

```python
def balanced(n):
    """Return the list of all balanced strings of n pairs of parentheses.

    >>> balanced(1)
    ['()']
    >>> balanced(2)
    ['(())', '()()']
    >>> balanced(3)
    ['((()))', '(()())', '(())()', '()(())', '()()()']
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
```

---

## P15. Hanoi with Adjacent Pegs

*Challenging · about 25 minutes · [`p15_hanoi_with_adjacent_pegs.py`](p15_hanoi_with_adjacent_pegs.py)*

The three pegs of the Towers of Hanoi stand in a row: peg 1 on the left,
peg 2 in the middle, and peg 3 on the right. This puzzle has one more
rule: a disk moves only to a peg next to its own. So the only moves are
`(1, 2)`, `(2, 1)`, `(2, 3)`, and `(3, 2)`, and no disk goes from peg 1 to
peg 3 in one move. The old rules stay: only the top disk of a peg moves,
and a disk never lies on a smaller disk.

Write `adjacent_hanoi(n, start, end)`, which returns the shortest list of
moves that takes a tower of `n` disks from the peg `start` to the peg
`end`. `n` is a non-negative integer, `start` and `end` are two different
pegs, and a move is a tuple `(from, to)`, as in the lecture.

There is exactly one shortest list of moves. Between the two outer pegs it
has 3 ** `n` - 1 moves, and between the middle peg and an outer peg it has
half as many.

Plan before you write. Think about the largest disk: which moves does it
make, and where must all the other disks be at each of these moves? A
tower that goes from one end of the row to the other end needs three
recursive calls, and a tower that goes to the next peg needs two.

The hidden tests use towers of at most 7 disks.

**Restrictions**

- Your solution must be recursive.

```python
def adjacent_hanoi(n, start, end):
    """Return the shortest list of moves between adjacent pegs that takes n disks
    from the peg start to the peg end.

    >>> adjacent_hanoi(1, 1, 3)
    [(1, 2), (2, 3)]
    >>> adjacent_hanoi(1, 2, 1)
    [(2, 1)]
    >>> adjacent_hanoi(2, 1, 2)
    [(1, 2), (2, 3), (1, 2), (3, 2)]
    >>> len(adjacent_hanoi(3, 1, 3))
    26
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. Every Tree with n Nodes

*Challenging · about 30 minutes · [`p16_every_tree_with_n_nodes.py`](p16_every_tree_with_n_nodes.py)*

Write `all_trees(n)`, which returns the list of all trees with `n` nodes.
`n` is a positive integer.

Two trees are the same if they have the same shape, and the order of the
branches belongs to the shape: a tree whose first branch is a leaf and
whose second branch is not is another tree than its mirror image. The
label of every node is the number of nodes of the tree whose root it is,
so the label of a leaf is 1 and the label of the root of the whole tree is
`n`. With every branch below its tree, these are the two trees with 3
nodes:

```text
3          3
  2          1
    1        1
```

The list has every tree once, in any order. There are 5 trees with 4
nodes, 14 with 5 nodes, and 42 with 6 nodes.

Plan before you write. A tree with `n` nodes is a root and a list of trees
that have `n` - 1 nodes together. So write a second function, which
returns all lists of trees that have a given number of nodes together, and
let the two functions call each other. For the lists of trees, make one
case for every size that the first tree can have. Build the trees with
`tree` from the module `sicp`.

The hidden tests use `n` up to 8, for which there are 429 trees.

```python
from sicp import tree, label, branches, is_leaf


def all_trees(n):
    """Return the list of all trees with n nodes.

    >>> all_trees(1)
    [tree(1)]
    >>> all_trees(2)
    [tree(2, [tree(1)])]
    >>> sorted([str(t) for t in all_trees(3)])
    ['tree(3, [tree(1), tree(1)])', 'tree(3, [tree(2, [tree(1)])])']
    >>> len(all_trees(4))
    5
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
```
