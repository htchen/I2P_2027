# Week 10 Practice — State and Mutation

19 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_an_accumulator.py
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
| 1 | [An Accumulator](#p01-an-accumulator) | Fundamental | 8 | [`p01_an_accumulator.py`](p01_an_accumulator.py) |
| 2 | [Taking Turns](#p02-taking-turns) | Fundamental | 8 | [`p02_taking_turns.py`](p02_taking_turns.py) |
| 3 | [Map in Place](#p03-map-in-place) | Fundamental | 8 | [`p03_map_in_place.py`](p03_map_in_place.py) |
| 4 | [A Table of Totals](#p04-a-table-of-totals) | Fundamental | 8 | [`p04_a_table_of_totals.py`](p04_a_table_of_totals.py) |
| 5 | [Fix the Times Table](#p05-fix-the-times-table) | Fundamental | 8 | [`p05_fix_the_times_table.py`](p05_fix_the_times_table.py) |
| 6 | [A Monitored Function](#p06-a-monitored-function) | Standard | 12 | [`p06_a_monitored_function.py`](p06_a_monitored_function.py) |
| 7 | [Sorting in Place](#p07-sorting-in-place) | Standard | 15 | [`p07_sorting_in_place.py`](p07_sorting_in_place.py) |
| 8 | [Turning a Table Around](#p08-turning-a-table-around) | Standard | 12 | [`p08_turning_a_table_around.py`](p08_turning_a_table_around.py) |
| 9 | [A Deep Copy](#p09-a-deep-copy) | Standard | 12 | [`p09_a_deep_copy.py`](p09_a_deep_copy.py) |
| 10 | [Find and Fix: Removing Items](#p10-find-and-fix-removing-items) | Standard | 15 | [`p10_find_and_fix_removing_items.py`](p10_find_and_fix_removing_items.py) |
| 11 | [A Protected Account](#p11-a-protected-account) | Intermediate | 20 | [`p11_a_protected_account.py`](p11_a_protected_account.py) |
| 12 | [Two Numbers with a Given Sum](#p12-two-numbers-with-a-given-sum) | Intermediate | 18 | [`p12_two_numbers_with_a_given_sum.py`](p12_two_numbers_with_a_given_sum.py) |
| 13 | [Paths through a Grid](#p13-paths-through-a-grid) | Intermediate | 20 | [`p13_paths_through_a_grid.py`](p13_paths_through_a_grid.py) |
| 14 | [Counting Lists](#p14-counting-lists) | Intermediate | 20 | [`p14_counting_lists.py`](p14_counting_lists.py) |
| 15 | [A Memo Table of Limited Size](#p15-a-memo-table-of-limited-size) | Challenging | 30 | [`p15_a_memo_table_of_limited_size.py`](p15_a_memo_table_of_limited_size.py) |
| 16 | [Undo and Redo](#p16-undo-and-redo) | Challenging | 30 | [`p16_undo_and_redo.py`](p16_undo_and_redo.py) |
| 17 | [Write the Tests: Move to the Front](#p17-write-the-tests-move-to-the-front) | Standard | 15 | [`p17_write_the_tests_move_to_the_front.py`](p17_write_the_tests_move_to_the_front.py) |
| 18 | [Read and Review: The Rows in Order](#p18-read-and-review-the-rows-in-order) | Standard | 15 | [`p18_read_and_review_the_rows_in_order.py`](p18_read_and_review_the_rows_in_order.py) |
| 19 | [Read and Extend: Passing a Book On](#p19-read-and-extend-passing-a-book-on) | Intermediate | 25 | [`p19_read_and_extend_passing_a_book_on.py`](p19_read_and_extend_passing_a_book_on.py) |

---

## P01. An Accumulator

*Fundamental · about 8 minutes · [`p01_an_accumulator.py`](p01_an_accumulator.py)*

An accumulator is a function that keeps a running total. Each time it is
called with a number, it adds the number to its total and returns the new
total.

Write `make_accumulator(total)`. It returns an accumulator whose total
starts at the number `total`. Every accumulator has a total of its own:
adding to one of them does not change another.

```python
def make_accumulator(total):
    """Return a function that adds its argument to a running total and
    returns the new total. The total starts at the number total.

    >>> acc = make_accumulator(100)
    >>> acc(10)
    110
    >>> acc(10)
    120
    >>> other = make_accumulator(0)
    >>> other(5)
    5
    >>> acc(1)
    121
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Taking Turns

*Fundamental · about 8 minutes · [`p02_taking_turns.py`](p02_taking_turns.py)*

Write `make_cycle(items)`. It returns a function of no arguments that hands
out the items of the sequence `items` in turn: the first call returns the
first item, the second call the second item, and so on. After the last item
the function begins again with the first.

`items` is a list or a tuple with at least one item, and it stays as it is.
Every function that `make_cycle` returns keeps a place of its own: a call
of one of them does not move another.

```python
def make_cycle(items):
    """Return a function of no arguments that returns the items of the
    sequence items one after the other, and begins again after the last.

    >>> light = make_cycle(["green", "yellow", "red"])
    >>> light()
    'green'
    >>> light()
    'yellow'
    >>> light()
    'red'
    >>> light()
    'green'
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. Map in Place

*Fundamental · about 8 minutes · [`p03_map_in_place.py`](p03_map_in_place.py)*

The list comprehension `[f(x) for x in s]` makes a new list and leaves the
list `s` as it is. Write `map_in_place(f, s)`, which changes the list `s`
itself: every item `x` is replaced by `f(x)`.

The function calls `f` once for each item, from the first item to the
last, and it returns `None`.

```python
def map_in_place(f, s):
    """Replace every item x of the list s by f(x).

    >>> numbers = [1, 2, 3]
    >>> map_in_place(lambda x: x * x, numbers)
    >>> numbers
    [1, 4, 9]
    >>> words = ["to", "be", "or"]
    >>> print(map_in_place(len, words))
    None
    >>> words
    [2, 2, 2]
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. A Table of Totals

*Fundamental · about 8 minutes · [`p04_a_table_of_totals.py`](p04_a_table_of_totals.py)*

A shop writes down every sale as a pair `(name, amount)`: the name of what
was sold, and the amount of money. Write `totals(sales)`, which takes a
list of such pairs and returns a dictionary. Its keys are the names, and
the value of a name is the sum of all amounts with that name.

A name that occurs in no sale is not in the dictionary, and the list
`sales` stays as it is. The amounts are numbers, and they may be negative
(money that was paid back). The hidden tests do not look at the order of
the keys.

**Restrictions**

- Do not import anything.

```python
def totals(sales):
    """Return a dictionary from each name in the list of pairs sales to the
    sum of the amounts with that name.

    >>> totals([("tea", 30), ("tea", 30)])
    {'tea': 60}
    >>> table = totals([("tea", 30), ("milk", 25), ("tea", 30)])
    >>> table["tea"], table["milk"], len(table)
    (60, 25, 2)
    >>> totals([])
    {}
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Times Table

*Fundamental · about 8 minutes · [`p05_fix_the_times_table.py`](p05_fix_the_times_table.py)*

`times_table(n)` should return the multiplication table of the numbers 1 to
`n` as a list of `n` rows. Each row is a list of `n` numbers: the item at
position `j` of the row at position `i` is `(i + 1) * (j + 1)`.

For every `n` above 1 the function below returns a table whose rows all
show the same numbers. Find the mistake and repair it.

```python
def times_table(n):
    """Return the multiplication table of the numbers 1 to n as a list of rows.

    >>> times_table(3)
    [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
    >>> times_table(1)
    [[1]]
    """
    table = [[0] * n] * n
    for i in range(n):
        for j in range(n):
            table[i][j] = (i + 1) * (j + 1)
    return table
```

---

## P06. A Monitored Function

*Standard · about 12 minutes · [`p06_a_monitored_function.py`](p06_a_monitored_function.py)*

When a program is tested, it is useful to know how often a function is
called. Write `make_monitored(f)`. The argument `f` is a function of one
argument. The result is a function `mf`, also of one argument, that keeps a
count of its own:

- `mf("how-many-calls?")` returns the count;
- `mf("reset-count")` sets the count back to 0 and returns `None`;
- for any other argument `x`, `mf(x)` adds 1 to the count and returns
  `f(x)`.

The count starts at 0. The two special strings are not passed on to `f`,
and they are not counted. `mf` calls `f` once for every other argument,
also for a string. Every function that `make_monitored` returns has a count
of its own.

```python
def make_monitored(f):
    """Return a function that works as the function f of one argument and
    counts how often it is called.

    >>> double = make_monitored(lambda x: 2 * x)
    >>> double(21)
    42
    >>> double("ab")
    'abab'
    >>> double("how-many-calls?")
    2
    >>> double("reset-count")
    >>> double("how-many-calls?")
    0
    >>> double(5)
    10
    >>> double("how-many-calls?")
    1
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Sorting in Place

*Standard · about 15 minutes · [`p07_sorting_in_place.py`](p07_sorting_in_place.py)*

`sorted(s)` returns a new list. This problem sorts a list *in place*, the
way many people sort the cards in their hand: the cards on the left are in
order, and the next card is moved to the left until it stands in its place.

Write two functions. Both change the list `s`, and both return `None`.

- `insert_into_sorted(s, k)`. The items at positions 0 to `k - 1` of `s`
  are in increasing order. The function moves the item at position `k` to
  the left, so that afterwards the items at positions 0 to `k` are in
  increasing order. The items after position `k` stay where they are.
- `insertion_sort(s)` puts all items of `s` in increasing order. It calls
  `insert_into_sorted` for one position after the other.

Items may occur more than once. The lists of the hidden tests have at most
300 items.

**Restrictions**

- Do not use `sort`.
- Do not use `sorted`.
- Do not import anything.
- Your solution must use `insert_into_sorted`.

```python
def insert_into_sorted(s, k):
    """Move the item at position k of the list s to the left, so that the
    items at positions 0 to k are in increasing order. The items at
    positions 0 to k - 1 are in increasing order already.

    >>> hand = [2, 5, 8, 3, 9, 1]
    >>> insert_into_sorted(hand, 3)
    >>> hand
    [2, 3, 5, 8, 9, 1]
    >>> insert_into_sorted(hand, 4)
    >>> hand
    [2, 3, 5, 8, 9, 1]
    >>> insert_into_sorted(hand, 5)
    >>> hand
    [1, 2, 3, 5, 8, 9]
    """
    "*** YOUR CODE HERE ***"


def insertion_sort(s):
    """Put the items of the list s in increasing order.

    >>> numbers = [4, 1, 3, 1, 2]
    >>> insertion_sort(numbers)
    >>> numbers
    [1, 1, 2, 3, 4]
    >>> words = ["pear", "fig", "apple"]
    >>> print(insertion_sort(words))
    None
    >>> words
    ['apple', 'fig', 'pear']
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Turning a Table Around

*Standard · about 12 minutes · [`p08_turning_a_table_around.py`](p08_turning_a_table_around.py)*

A dictionary finds the value of a key at once. The question in the other
direction, "which keys have this value?", needs a second table.

Write `invert(table)`. It returns a new dictionary whose keys are the
values of the dictionary `table`. The value of each of them is the list of
all keys of `table` that have that value, in the order in which `table`
gives them. For the table `{"ann": "tea", "bob": "milk", "cho": "tea"}`
the result is `{"tea": ["ann", "cho"], "milk": ["bob"]}`.

`table` stays as it is. Its values are numbers, strings, or tuples of
these. The hidden tests look at the order of the keys inside each list, but
not at the order of the keys of the result.

**Restrictions**

- Do not import anything.

```python
def invert(table):
    """Return a dictionary from each value of the dictionary table to the
    list of the keys that have that value.

    >>> drinks = {"ann": "tea", "bob": "milk", "cho": "tea"}
    >>> invert(drinks)
    {'tea': ['ann', 'cho'], 'milk': ['bob']}
    >>> invert({1: 1, 2: 4, -2: 4, -1: 1, 0: 0})[4]
    [2, -2]
    >>> invert({})
    {}
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. A Deep Copy

*Standard · about 12 minutes · [`p09_a_deep_copy.py`](p09_a_deep_copy.py)*

The slice `s[:]` copies a list, but only its outer row of boxes: a list
that is an item of `s` is shared by `s` and the copy. A change inside that
list shows in both.

```python
grid = [[1, 2], [3, 4]]
copy = grid[:]
copy[0][0] = 99
print(grid)             # [[99, 2], [3, 4]]
```

Write `deep_copy(s)`. It returns a new list that is equal to the list `s`
and shares no list with it: every list inside `s`, at every depth, is
copied as well. An item that is not a list is kept as it is. `s` itself
stays as it is.

In the hidden tests no list occurs twice inside `s`, and the lists are
nested at most 60 deep.

**Restrictions**

- Your solution must be recursive.
- Do not import anything.

```python
def deep_copy(s):
    """Return a copy of the list s in which every list inside s, at every
    depth, is a new list.

    >>> grid = [[1, 2], [3, 4]]
    >>> copy = deep_copy(grid)
    >>> copy
    [[1, 2], [3, 4]]
    >>> copy[0][0] = 99
    >>> grid
    [[1, 2], [3, 4]]
    >>> deep_copy([1, [2, [3, [4]]], "five"])
    [1, [2, [3, [4]]], 'five']
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: Removing Items

*Standard · about 15 minutes · [`p10_find_and_fix_removing_items.py`](p10_find_and_fix_removing_items.py)*

`remove_all(s, x)` is supposed to remove every item that is equal to `x`
from the list `s`. It changes the list `s` itself, the items that remain
keep their order, and it returns `None`.

```python
def remove_all(s, x):
    for item in s:
        if item == x:
            s.remove(item)
```

For many lists the function does what it should. For others, an item that
is equal to `x` is still in the list afterwards. Do two things.

1. Bind the name `counterexample` to a tuple `(s, x)`: a list `s` of at
   most 6 integers and an integer `x`, such that the list still has an
   item equal to `x` after the call `remove_all(s, x)`.
2. Write `fixed_remove_all(s, x)`, which does for every list what
   `remove_all` is supposed to do.

The lists of the hidden tests have at most 1000 items.

```python
counterexample = ([1, 2, 1, 3], 1)


def fixed_remove_all(s, x):
    """Remove every item that is equal to x from the list s.

    >>> numbers = [1, 2, 1, 3]
    >>> fixed_remove_all(numbers, 1)
    >>> numbers
    [2, 3]
    >>> numbers = [5, 5, 1, 5, 5, 5]
    >>> print(fixed_remove_all(numbers, 5))
    None
    >>> numbers
    [1]
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. A Protected Account

*Intermediate · about 20 minutes · [`p11_a_protected_account.py`](p11_a_protected_account.py)*

`make_account` of the lecture returns two functions, `deposit` and
`withdraw`, that share one balance. Whoever holds the two functions can use
the account. This problem protects the account with a password.

Write `make_protected(balance, password)`. It returns the two functions
`deposit` and `withdraw`, in that order. Each of them takes two arguments:
an amount and a password, which is a string. A call follows these rules, in
this order.

1. If the account is locked, the call returns the string
   `"Account locked"`, and nothing else happens.
2. If the password of the call is not the password of the account, the
   call returns `"Wrong password"`, and the balance stays as it is. When
   this is the third call in a row with a wrong password, the account is
   locked from then on, for ever. The calls of both functions count
   together.
3. Otherwise the password is right, and the row of wrong passwords is
   over: the count begins again at zero. `deposit` adds the amount to the
   balance and returns the new balance. `withdraw` returns
   `"Insufficient funds"` if the amount is greater than the balance;
   otherwise it subtracts the amount and returns the new balance.

Every account has a balance, a password, and a count of its own.

```python
def make_protected(balance, password):
    """Return the functions deposit and withdraw of an account that is
    protected by a password.

    >>> deposit, withdraw = make_protected(100, "sesame")
    >>> withdraw(30, "sesame")
    70
    >>> deposit(50, "open")
    'Wrong password'
    >>> withdraw(500, "sesame")
    'Insufficient funds'
    >>> [withdraw(10, word) for word in ["a", "b", "sesame"]]
    ['Wrong password', 'Wrong password', 60]
    >>> [deposit(1, word) for word in ["c", "d", "e"]]
    ['Wrong password', 'Wrong password', 'Wrong password']
    >>> deposit(1, "sesame")
    'Account locked'
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. Two Numbers with a Given Sum

*Intermediate · about 18 minutes · [`p12_two_numbers_with_a_given_sum.py`](p12_two_numbers_with_a_given_sum.py)*

Write `pair_with_sum(numbers, total)`. It looks in the list of integers
`numbers` for two items at different positions whose sum is `total`, and
returns the two positions as a tuple `(i, j)` with `i < j`. If there is no
such pair, it returns `None`. The list stays as it is.

If there are several pairs, the result is the pair with the smallest `j`,
and if several pairs have that `j`, the one with the smallest `i`. For
`[4, 7, 3, 6]` and the total 10 the pairs are `(0, 3)` and `(1, 2)`, and
the result is `(1, 2)`.

The obvious way tries every pair of positions: about n²/2 pairs for a list
of n numbers. A dictionary does much better. Walk along the list once, and
keep the numbers that you have passed in a dictionary, each with its
position. For each new number, one lookup says whether its partner was
passed already.

Some hidden tests use lists of 2000 numbers and count how often your
function compares numbers with `==`, `<`, and the other comparison
operators. They allow 40 comparisons for each number of the list. A lookup
in a dictionary or a set costs about one comparison, but `x in s` for a
list `s` may cost one for every item of `s`. A function that tries every
pair is stopped.

**Restrictions**

- Do not import anything.

```python
def pair_with_sum(numbers, total):
    """Return the positions (i, j), i < j, of two items of the list numbers
    whose sum is total, or None if there are none. Of several pairs, the
    one with the smallest j is returned, and then the smallest i.

    >>> pair_with_sum([4, 7, 3, 6], 10)
    (1, 2)
    >>> pair_with_sum([5, 1, 5], 10)
    (0, 2)
    >>> print(pair_with_sum([5, 1, 6], 10))
    None
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. Paths through a Grid

*Intermediate · about 20 minutes · [`p13_paths_through_a_grid.py`](p13_paths_through_a_grid.py)*

A robot stands in the top left cell of a grid and wants to reach the bottom
right cell. With every step it moves one cell to the right or one cell
down. Some cells are walls, and the robot cannot enter them.

The grid is a list of strings of the same length, one string for each row
from top to bottom: `"."` is a free cell and `"#"` is a wall. Write
`count_grid_paths(grid)`, which returns the number of different paths of
the robot. If the first cell or the last cell is a wall, there is no path.

```python
grid = ["..#",
        "...",
        "#.."]
```

For this grid the result is 4.

`count_paths` of Week 8 counted the paths over a board without walls by
tree recursion, and it needed a call for every path. The grids of the
hidden tests have up to 18 rows and 18 columns, and a grid of that size
without walls has 2,333,606,220 paths: a function that walks along every
path does not finish in time. The number of paths from a cell to the last
cell is needed again and again. Keep these numbers in a table, as
`fib_memo` of the lecture does.

**Restrictions**

- Do not import anything.

```python
def count_grid_paths(grid):
    """Return the number of paths from the top left cell to the bottom
    right cell of the grid that go only right and down and avoid the walls.

    >>> count_grid_paths(["..#", "...", "#.."])
    4
    >>> count_grid_paths(["...", "...", "..."])
    6
    >>> count_grid_paths([".#", "#."])
    0
    >>> count_grid_paths(["." * 18] * 18)
    2333606220
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. Counting Lists

*Intermediate · about 20 minutes · [`p14_counting_lists.py`](p14_counting_lists.py)*

How many lists are there in `[[1, 2], [3, [4]]]`? Four: the outer list,
`[1, 2]`, `[3, [4]]`, and `[4]`. The question is harder when a list is
shared.

```python
row = [0, 0]
grid = [row, row, row]
```

`grid` is displayed with three rows, but there are only two lists: `grid`,
and the one list that is its item three times. A list can even hold itself:

```python
loop = [1, 2]
loop.append(loop)
```

Write `count_lists(s)`. It returns the number of different list *objects*
that can be reached from the list `s`: `s` itself, the items of `s` that
are lists, the items of those that are lists, and so on. A list that is
reached in several ways is counted once. Two lists that are equal, but are
not the same object, are two lists. An item that is not a list is not
looked into. For `grid` the result is 2, and for `loop` it is 1.

Two hints. A list cannot be put into a set or be the key of a dictionary.
And `x in seen` compares with `==`, which takes two equal lists for one
list: keep the lists that were counted in a list, and compare with `is`.

The hidden tests reach at most 300 lists, and a recursion that follows the
items of the lists never has to go more than 100 calls deep.

**Restrictions**

- Do not import anything.

```python
def count_lists(s):
    """Return the number of different list objects that can be reached
    from the list s, with s itself.

    >>> count_lists([[1, 2], [3, [4]]])
    4
    >>> row = [0, 0]
    >>> count_lists([row, row, row])
    2
    >>> count_lists([[0, 0], [0, 0], [0, 0]])
    4
    >>> loop = [1, 2]
    >>> loop.append(loop)
    >>> count_lists(loop)
    1
    """
    "*** YOUR CODE HERE ***"
```

---

## P15. A Memo Table of Limited Size

*Challenging · about 30 minutes · [`p15_a_memo_table_of_limited_size.py`](p15_a_memo_table_of_limited_size.py)*

`memo` of the lecture keeps every result that it has computed, so its table
grows without limit. A program that runs for a long time cannot afford
that. This problem keeps the results that were used most recently and
forgets the others.

Write `memo_limited(f, size)`. `f` is a function of one argument, and
`size` is a whole number, at least 1. The result is a function `g` of one
argument that has a table of its own with room for `size` results. A call
`g(x)` works as follows.

- If the table has a result for `x`, the call returns it and does not call
  `f`.
- Otherwise the call computes `f(x)`. When `f` has returned, the call
  stores the result for `x` in the table and returns it. If the table
  holds `size` results at that moment, one of them is removed first: the
  one that was used longest ago.

A result is *used* when it is stored, and every time it is returned from
the table. With `size` 2, the calls `g(3)`, `g(4)`, `g(3)`, `g(5)` leave
the results for 3 and 5 in the table: when the result for 5 is stored, the
result for 4 is the one that was used longest ago.

The arguments are numbers, strings, or tuples of these. `f` may return any
value, also `None` or 0. And `f` may call `g`, as a recursive function does
whose name was bound to its version with a table.

**Restrictions**

- Do not import anything.

```python
def memo_limited(f, size):
    """Return a function that works as the function f of one argument and
    keeps the size results that were used most recently in a table.

    >>> seen = []
    >>> def square(x):
    ...     seen.append(x)
    ...     return x * x
    >>> fast = memo_limited(square, 2)
    >>> [fast(3), fast(4), fast(3), fast(5), fast(4), fast(5)]
    [9, 16, 9, 25, 16, 25]
    >>> seen
    [3, 4, 5, 4]
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. Undo and Redo

*Challenging · about 30 minutes · [`p16_undo_and_redo.py`](p16_undo_and_redo.py)*

Most programs that edit something have the commands *undo* and *redo*.
This problem builds them for a very simple document: a list of items that
grows and shrinks at its end.

Write `make_document()`. It returns a dictionary of five functions that
share the state of one document, which is empty at first.

- `doc["add"](item)` adds the item at the end of the document.
- `doc["remove"]()` removes the last item of the document and returns it.
  For an empty document it returns `None`, and the call is not a change.
- `doc["undo"]()` takes back the latest change that has not been taken
  back, so that the document is as it was before that change, and returns
  `True`. If there is no change to take back, it returns `False`.
- `doc["redo"]()` makes the change again that the latest `undo` took back,
  and returns `True`. If there is no such change, it returns `False`.
- `doc["items"]()` returns the items of the document as a new list.

The calls of `add` and `remove` are the changes. Several calls of `undo`
take back several changes, the latest change first, and several calls of
`redo` make them again, in the opposite order. After a new change, the
changes that were taken back are forgotten: `redo` returns `False`.

Whoever changes the list that `items` has returned must not change the
document by it. Every document has a state of its own. The items of the
hidden tests are numbers and strings, and no test makes more than 1000
changes.

**Restrictions**

- Do not import anything.

```python
def make_document():
    """Return a dictionary with the functions add, remove, undo, redo, and
    items of a new document.

    >>> doc = make_document()
    >>> doc["add"]("a")
    >>> doc["add"]("b")
    >>> doc["add"]("c")
    >>> doc["remove"]()
    'c'
    >>> doc["undo"]()
    True
    >>> doc["items"]()
    ['a', 'b', 'c']
    >>> doc["undo"](), doc["undo"](), doc["items"]()
    (True, True, ['a'])
    >>> doc["redo"](), doc["items"]()
    (True, ['a', 'b'])
    >>> doc["add"]("z")
    >>> doc["redo"](), doc["items"]()
    (False, ['a', 'b', 'z'])
    """
    "*** YOUR CODE HERE ***"
```

---

## P17. Write the Tests: Move to the Front

*Standard · about 15 minutes · [`p17_write_the_tests_move_to_the_front.py`](p17_write_the_tests_move_to_the_front.py)*

Somebody has written a function `move_to_front(items, x)`. It takes a list
of integers and an integer `x`, and it should move `x` to the front of
the list. The function changes the list `items` itself and returns
`None`. The other items keep their order. If `x` stands in the list more
than once, only the first `x` moves. If `x` is not in the list, the list
stays as it is. You do not see this function, and you do not write it.
You write the tests that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect([3, 1, 2], 1, [1, 3, 2])` says: "after the call
`move_to_front(items, 1)`, a list `items` that was `[3, 1, 2]` is
`[1, 3, 2]`". Write your tests in the body of `my_tests`, at most 7 of
them.

The hidden tests try your tests on several versions of `move_to_front`.
All of them are wrong: for at least one list and one integer, each leaves
a wrong list behind or stops with an error. Every version works on a copy
of your list. Your tests *catch* a wrong version if one of them asks for
arguments at which the version is wrong. You earn points for every wrong
version that your tests catch.

So do not ask which arguments are typical. Ask where somebody who writes
this function could make a mistake, and put your tests there. Think of
the places at which `x` can stand, of how often it can stand in the list,
and of the lists that the function must be able to take.

- The first argument of `expect` is a list of at most 6 integers, which
  may be empty. The second is an integer, and the third is the list after
  the call. A test that expects a wrong list catches nothing and costs
  points: it would reject a function that is right.
- Only your first 7 tests count. Of two tests with the same list and the
  same integer, only the first counts.

```python
def expect(items, x, result):
    """Say that move_to_front(items, x) should turn the list items into result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect([3, 1, 2], 1, [1, 3, 2])
    [3, 1, 2] with 1 moved to the front should be [1, 3, 2]
    >>> expect([5, 8, 6, 9], 8, [8, 5, 6, 9])
    [5, 8, 6, 9] with 8 moved to the front should be [8, 5, 6, 9]
    """
    print(items, "with", x, "moved to the front should be", result)


def my_tests():
    """Test move_to_front: call expect once for each test, at most 7 times."""
    "*** YOUR CODE HERE ***"
```

---

## P18. Read and Review: The Rows in Order

*Standard · about 15 minutes · [`p18_read_and_review_the_rows_in_order.py`](p18_read_and_review_the_rows_in_order.py)*

A *table* is a list of rows, and a row is a list of integers. The function
`sorted_rows` below returns a table with the rows of a table, each row in
increasing order. It is right, and it is careful: the list that it
returns and every row in it are new lists, and it does not change its
argument.

Six people have each changed `sorted_rows`, and the results are
`sorted_rows_a` to `sorted_rows_f`. Each of them says: "my version returns
the same results." In this problem a version *returns the same results*
if all of this is true for every table:

- the value that it returns is equal to the value that `sorted_rows`
  returns;
- after the call, the table is as it was before the call;
- the list that it returns is a new list, and so is every row in it:
  none of them is the table itself or a row of the table.

Read the six versions and review them. Below the functions, replace each
`"?"`:

- by the string `"same"`, if the version returns the same results for
  every table;
- by a table for which it does not: for this table, one of the three
  sentences above is false.

`change_a` belongs to `sorted_rows_a`, `change_b` to `sorted_rows_b`, and
so on. Do not change the functions.

Decide by reading first. Ask of each version which lists it makes, which
lists it changes, and to which lists it only gives another name. Then you
may call the functions at the prompt, to test what you think: `==` tells
whether two lists are equal, and `is` whether they are the same list.

A table of yours has at most 3 rows, and a row has at most 3 integers. A
table that shows the difference but is larger than it needs to be earns a
part of the points. The size of a table is the number of its rows plus
the number of its integers: the size of `[[2, 1], []]` is 4.

```python
def sorted_rows(table):
    """Return a new table with new rows: the rows of table, each in increasing order.

    >>> sorted_rows([[3, 1, 2], [5, 4]])
    [[1, 2, 3], [4, 5]]
    >>> sorted_rows([[2, 2, 1], [], [7]])
    [[1, 2, 2], [], [7]]
    """
    result = []
    for row in table:
        result.append(sorted(row))
    return result


def sorted_rows_a(table):
    """A changed version of sorted_rows: the method sort, and then a copy of the row."""
    result = []
    for row in table:
        row.sort()
        result.append(row[:])
    return result


def sorted_rows_b(table):
    """A changed version of sorted_rows: a copy of the table, and then row by row."""
    result = table[:]
    for k in range(len(result)):
        result[k] = sorted(result[k])
    return result


def sorted_rows_c(table):
    """A changed version of sorted_rows: the integers of a row pass through a set."""
    result = []
    for row in table:
        result.append(sorted(set(row)))
    return result


def sorted_rows_d(table):
    """A changed version of sorted_rows: an empty table needs no work."""
    if table == []:
        return table
    return [sorted(row) for row in table]


def sorted_rows_e(table):
    """A changed version of sorted_rows: a copy of the row, and then the method sort."""
    result = []
    for row in table:
        new = row[:]
        new.sort()
        result.append(new)
    return result


def sorted_rows_f(table):
    """A changed version of sorted_rows: a short row is in order already."""
    result = []
    for row in table:
        if len(row) < 2:
            result.append(row)
        else:
            result.append(sorted(row))
    return result


change_a = "?"
change_b = "?"
change_c = "?"
change_d = "?"
change_e = "?"
change_f = "?"
```

---

## P19. Read and Extend: Passing a Book On

*Intermediate · about 25 minutes · [`p19_read_and_extend_passing_a_book_on.py`](p19_read_and_extend_passing_a_book_on.py)*

The file below holds a small program for a library. It keeps the copies
that are on the shelf, the books that each member holds, and a history
of what has happened. Read it before you write anything: find out what
each function returns, which rules a loan must follow, and what the
history records.

Add one function, `pass_on(library, giver, taker, title)`. The member
`giver` hands a book straight to the member `taker`, and the book does
not wait on the shelf in between.

- For the library this is a return by `giver`, followed at once by a
  loan to `taker`. Afterwards everything is as these two steps leave it,
  the history too, and the function returns `True`.
- It is possible only if `giver` holds the book, and if `taker` may hold
  it by the rules that the program has for a loan. How many copies stand
  on the shelf does not matter.
- If it is not possible, the function returns `False` and nothing
  changes: not the loans, not their order, not the shelf, and not the
  history.

Work with the given functions, and do not change them. Your function has
no index, and it does not look into the library itself: many of the
hidden tests replace the given functions by others, which store a
library in another way.

`giver` and `taker` are two different members. The names of the members
and the titles are strings.

**Restrictions**

- Do not use indexing or slicing.

```python
LIMIT = 3          # a member may hold this many books, and no more


def make_counter():
    """Return a function that returns 1, 2, 3, and so on: at every call the
    next number. (Given.)"""
    count = 0

    def next_number():
        nonlocal count
        count = count + 1
        return count

    return next_number


def make_library():
    """Return a new library: no books, no loans, and an empty history. (Given.)"""
    return {"shelf": {}, "loans": {}, "events": [], "number": make_counter()}


def add_copies(library, title, n):
    """Put n more copies of the book title on the shelf. (Given.)"""
    shelf = library["shelf"]
    shelf[title] = shelf.get(title, 0) + n


def on_shelf(library, title):
    """Return the number of copies of the book title on the shelf. (Given.)"""
    return library["shelf"].get(title, 0)


def loans_of(library, member):
    """Return a new list of the titles that the member holds, the earliest
    loan first. (Given.)"""
    return list(library["loans"].get(member, []))


def holders(library, title):
    """Return a new list of the members who hold the book title, in the order
    of their names. (Given.)"""
    result = []
    for member in library["loans"]:
        if title in library["loans"][member]:
            result.append(member)
    result.sort()
    return result


def copies(library, title):
    """Return the number of copies of the book title that the library owns:
    those on the shelf and those that members hold. (Given.)"""
    return on_shelf(library, title) + len(holders(library, title))


def may_borrow(library, member, title):
    """Return True if the member may borrow the book title now. (Given.)"""
    held = loans_of(library, member)
    if title in held or len(held) >= LIMIT:
        return False
    return on_shelf(library, title) > 0


def record(library, what, member, title):
    """Write an event with the next number at the end of the history. (Given.)"""
    number = library["number"]()
    library["events"].append((number, what, member, title))


def borrow(library, member, title):
    """Lend the book title to the member, if the member may borrow it. Return
    True if the book was lent, and False if not. (Given.)"""
    if not may_borrow(library, member, title):
        return False
    library["shelf"][title] = library["shelf"][title] - 1
    if member not in library["loans"]:
        library["loans"][member] = []
    library["loans"][member].append(title)
    record(library, "borrow", member, title)
    return True


def give_back(library, member, title):
    """Take the book title back from the member. Return True if the member
    held it, and False if not. (Given.)"""
    if title not in loans_of(library, member):
        return False
    library["loans"][member].remove(title)
    if library["loans"][member] == []:
        del library["loans"][member]
    library["shelf"][title] = library["shelf"][title] + 1
    record(library, "return", member, title)
    return True


def history(library):
    """Return a new list of the events so far, the earliest first. An event is
    a tuple (number, what, member, title). (Given.)"""
    return list(library["events"])


def members(library):
    """Return a list of the members who hold a book, in the order of their
    names. (Given.)"""
    return sorted(library["loans"])


def titles(library):
    """Return a list of the titles of the library, in increasing order. (Given.)"""
    return sorted(library["shelf"])


def report(library):
    """Return a list with one string for each member who holds a book: the
    name and the number of books. (Given.)"""
    lines = []
    for member in members(library):
        count = len(loans_of(library, member))
        lines.append(f"{member}: {count}")
    return lines


def pass_on(library, giver, taker, title):
    """Let the member giver hand the book title to the member taker. Return
    True if the book was handed on, and False if that was not possible.

    >>> library = make_library()
    >>> add_copies(library, "Emma", 1)
    >>> borrow(library, "ann", "Emma")
    True
    >>> pass_on(library, "ann", "bob", "Emma")
    True
    >>> loans_of(library, "ann"), loans_of(library, "bob"), on_shelf(library, "Emma")
    ([], ['Emma'], 0)
    >>> pass_on(library, "ann", "bob", "Emma")
    False
    >>> for event in history(library):
    ...     print(event)
    (1, 'borrow', 'ann', 'Emma')
    (2, 'return', 'ann', 'Emma')
    (3, 'borrow', 'bob', 'Emma')
    """
    "*** YOUR CODE HERE ***"
```
