# Week 7 Practice — Sequence Processing

19 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_walking_down_a_list.py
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
| 1 | [Walking Down a List](#p01-walking-down-a-list) | Fundamental | 8 | [`p01_walking_down_a_list.py`](p01_walking_down_a_list.py) |
| 2 | [Ends and Middle](#p02-ends-and-middle) | Fundamental | 8 | [`p02_ends_and_middle.py`](p02_ends_and_middle.py) |
| 3 | [Running Totals](#p03-running-totals) | Fundamental | 8 | [`p03_running_totals.py`](p03_running_totals.py) |
| 4 | [One-Line Lists](#p04-one-line-lists) | Fundamental | 9 | [`p04_one_line_lists.py`](p04_one_line_lists.py) |
| 5 | [Fix the Differences](#p05-fix-the-differences) | Fundamental | 7 | [`p05_fix_the_differences.py`](p05_fix_the_differences.py) |
| 6 | [No Repeats in a Row](#p06-no-repeats-in-a-row) | Standard | 12 | [`p06_no_repeats_in_a_row.py`](p06_no_repeats_in_a_row.py) |
| 7 | [Rotate a List](#p07-rotate-a-list) | Standard | 10 | [`p07_rotate_a_list.py`](p07_rotate_a_list.py) |
| 8 | [Interleave Two Lists](#p08-interleave-two-lists) | Standard | 12 | [`p08_interleave_two_lists.py`](p08_interleave_two_lists.py) |
| 9 | [Abbreviations](#p09-abbreviations) | Standard | 12 | [`p09_abbreviations.py`](p09_abbreviations.py) |
| 10 | [Find and Fix: The Longest Run](#p10-find-and-fix-the-longest-run) | Standard | 12 | [`p10_find_and_fix_the_longest_run.py`](p10_find_and_fix_the_longest_run.py) |
| 11 | [Run-Length Encoding](#p11-run-length-encoding) | Intermediate | 20 | [`p11_run_length_encoding.py`](p11_run_length_encoding.py) |
| 12 | [Folding from Both Sides](#p12-folding-from-both-sides) | Intermediate | 20 | [`p12_folding_from_both_sides.py`](p12_folding_from_both_sides.py) |
| 13 | [Merging Intervals](#p13-merging-intervals) | Intermediate | 22 | [`p13_merging_intervals.py`](p13_merging_intervals.py) |
| 14 | [Tables of Numbers](#p14-tables-of-numbers) | Intermediate | 25 | [`p14_tables_of_numbers.py`](p14_tables_of_numbers.py) |
| 15 | [Merge Sort on Linked Lists](#p15-merge-sort-on-linked-lists) | Challenging | 35 | [`p15_merge_sort_on_linked_lists.py`](p15_merge_sort_on_linked_lists.py) |
| 16 | [Eight Queens](#p16-eight-queens) | Challenging | 40 | [`p16_eight_queens.py`](p16_eight_queens.py) |
| 17 | [Write the Tests: The Second Largest Value](#p17-write-the-tests-the-second-largest-value) | Standard | 15 | [`p17_write_the_tests_the_second_largest_value.py`](p17_write_the_tests_the_second_largest_value.py) |
| 18 | [Read and Review: The Peaks of a List](#p18-read-and-review-the-peaks-of-a-list) | Standard | 15 | [`p18_read_and_review_the_peaks_of_a_list.py`](p18_read_and_review_the_peaks_of_a_list.py) |
| 19 | [Read and Extend: The Groups of a Table](#p19-read-and-extend-the-groups-of-a-table) | Intermediate | 25 | [`p19_read_and_extend_the_groups_of_a_table.py`](p19_read_and_extend_the_groups_of_a_table.py) |

---

## P01. Walking Down a List

*Fundamental · about 8 minutes · [`p01_walking_down_a_list.py`](p01_walking_down_a_list.py)*

Write three functions on linked lists. A linked list is `nil` or a pair of
an item and a linked list. Take the lists apart with `first`, `rest`, and
`is_nil` from the module `sicp`.

- `second(s)` returns the second item of the linked list `s`, which has at
  least two items.
- `largest(s)` returns the largest number of the linked list of numbers `s`,
  which is not empty.
- `contains(s, x)` returns `True` if some item of the linked list `s` is
  equal to `x`, and `False` otherwise.

The examples build their lists with `llist`, which your own code may not
use. The lists of the hidden tests have at most 150 items.

**Restrictions**

- Work on linked lists with `pair`, `first`, `rest`, `nil`, and `is_nil`: no Python lists, no indexing or slicing, no `for` and no comprehensions, and no `llist` or `to_list`.

```python
from sicp import pair, first, rest, nil, is_nil


def second(s):
    """Return the second item of the linked list s.

    >>> from sicp import llist
    >>> second(llist(3, 1, 4))
    1
    >>> second(pair("a", pair("b", nil)))
    'b'
    """
    "*** YOUR CODE HERE ***"


def largest(s):
    """Return the largest number of the linked list s, which is not empty.

    >>> from sicp import llist
    >>> largest(llist(3, 1, 4, 1, 5))
    5
    >>> largest(llist(-2, -7))
    -2
    """
    "*** YOUR CODE HERE ***"


def contains(s, x):
    """Return True if some item of the linked list s is equal to x.

    >>> from sicp import llist
    >>> contains(llist(3, 1, 4), 4)
    True
    >>> contains(llist(3, 1, 4), 9)
    False
    >>> contains(nil, 9)
    False
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Ends and Middle

*Fundamental · about 8 minutes · [`p02_ends_and_middle.py`](p02_ends_and_middle.py)*

Write three functions that take a list apart with indices and slices. None
of them needs a loop.

- `middle(s)` returns the list `s` without its first item and without its
  last item. `s` has at least two items.
- `swap_ends(s)` returns the list `s` with its first item and its last item
  exchanged. `s` has at least two items.
- `halves(s)` returns a tuple of two lists: the first half of `s` and the
  second half. If the number of items is odd, the first half is the shorter
  one.

Each function returns new lists. None of them changes `s`.

**Restrictions**

- Do not use loops or comprehensions.

```python
def middle(s):
    """Return the list s without its first and its last item.

    >>> middle([3, 1, 4, 1, 5])
    [1, 4, 1]
    >>> middle([3, 1])
    []
    """
    "*** YOUR CODE HERE ***"


def swap_ends(s):
    """Return the list s with its first and its last item exchanged.

    >>> swap_ends([3, 1, 4, 1, 5])
    [5, 1, 4, 1, 3]
    >>> swap_ends([3, 1])
    [1, 3]
    """
    "*** YOUR CODE HERE ***"


def halves(s):
    """Return the first half and the second half of the list s, as a tuple.

    >>> halves([3, 1, 4, 1])
    ([3, 1], [4, 1])
    >>> halves([3, 1, 4, 1, 5])
    ([3, 1], [4, 1, 5])
    >>> halves([])
    ([], [])
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. Running Totals

*Fundamental · about 8 minutes · [`p03_running_totals.py`](p03_running_totals.py)*

Write two functions that walk through a list of numbers. A `for` statement
is the natural tool for both. Neither function changes `s`.

- `running_totals(s)` returns the list of the running totals of `s`: item
  `k` of the result is the sum of the items of `s` from position 0 up to and
  including position `k`. The result has as many items as `s`.
- `count_above(s, limit)` returns the number of items of `s` that are larger
  than `limit`.

```python
def running_totals(s):
    """Return the list of the sums of the first 1, 2, 3, ... items of the list s.

    >>> running_totals([3, 1, 4, 1, 5])
    [3, 4, 8, 9, 14]
    >>> running_totals([10])
    [10]
    >>> running_totals([])
    []
    """
    "*** YOUR CODE HERE ***"


def count_above(s, limit):
    """Return the number of items of the list s that are larger than limit.

    >>> count_above([3, 1, 4, 1, 5], 2)
    3
    >>> count_above([3, 1, 4, 1, 5], 5)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. One-Line Lists

*Fundamental · about 9 minutes · [`p04_one_line_lists.py`](p04_one_line_lists.py)*

Write each of the three functions with one list comprehension. The body of
each function is a single `return` statement.

- `multiples(n, k)` returns the list of the first `k` multiples of the
  integer `n`, starting with `n` itself: `n`, `2n`, `3n`, and so on, up to
  `kn`. `k` is 0 or more, and `n` may be zero or negative.
- `long_words(words, n)` returns the list of the strings of the list `words`
  that have more than `n` characters, in their order.
- `pairs_with_sum(n, total)` returns the list of all tuples `(i, j)` of
  integers with 1 <= `i` < `j` <= `n` and `i` + `j` equal to `total`. The
  tuples are ordered by `i`.

**Restrictions**

- The body of each required function must be a single `return` statement.

```python
def multiples(n, k):
    """Return the list n, 2n, 3n, ..., kn.

    >>> multiples(3, 4)
    [3, 6, 9, 12]
    >>> multiples(7, 1)
    [7]
    >>> multiples(7, 0)
    []
    """
    "*** YOUR CODE HERE ***"


def long_words(words, n):
    """Return the list of the strings of words that have more than n characters.

    >>> long_words(["to", "be", "or", "not", "to", "be"], 2)
    ['not']
    >>> long_words(["list", "of", "words"], 1)
    ['list', 'of', 'words']
    """
    "*** YOUR CODE HERE ***"


def pairs_with_sum(n, total):
    """Return the list of the tuples (i, j) with 1 <= i < j <= n and i + j == total.

    >>> pairs_with_sum(5, 6)
    [(1, 5), (2, 4)]
    >>> pairs_with_sum(4, 5)
    [(1, 4), (2, 3)]
    >>> pairs_with_sum(3, 10)
    []
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Differences

*Fundamental · about 7 minutes · [`p05_fix_the_differences.py`](p05_fix_the_differences.py)*

`differences(s)` should return the list of the differences between
neighbours in the list of numbers `s`: item `k` of the result is
`s[k + 1] - s[k]`. A list of `n` items has `n` - 1 pairs of neighbours, so
the result has `n` - 1 items, and a list with fewer than two items has no
differences at all.

The function below stops with an error for every list that is not empty,
and that is not its only mistake. Find the mistakes and repair them.

```python
def differences(s):
    """Return the list of the differences s[k + 1] - s[k] of the list s.

    >>> differences([3, 1, 4, 1, 5])
    [-2, 3, -3, 4]
    >>> differences([10, 20])
    [10]
    >>> differences([7])
    []
    """
    result = []
    for k in range(len(s)):
        result = result + [s[k] - s[k + 1]]
    return result
```

---

## P06. No Repeats in a Row

*Standard · about 12 minutes · [`p06_no_repeats_in_a_row.py`](p06_no_repeats_in_a_row.py)*

`compress(s)` takes a linked list and returns a linked list in which every
run of equal neighbours is replaced by one item. The order of the items is
kept. An item may still occur more than once in the result, if its
occurrences were not next to each other.

For example, the list (1 1 2 3 3 3 1) becomes (1 2 3 1).

Work with `pair`, `first`, `rest`, `nil`, and `is_nil`. The examples build
their lists with `llist`, which your own code may not use. The lists of the
hidden tests have at most 200 items.

**Restrictions**

- Work on linked lists with `pair`, `first`, `rest`, `nil`, and `is_nil`: no Python lists, no indexing or slicing, no `for` and no comprehensions, and no `llist` or `to_list`.

```python
from sicp import pair, first, rest, nil, is_nil


# Define your helper functions here.


def compress(s):
    """Return the linked list s with every run of equal neighbours as one item.

    >>> from sicp import llist
    >>> compress(llist(1, 1, 2, 3, 3, 3, 1))
    pair(1, pair(2, pair(3, pair(1, nil))))
    >>> compress(llist("a", "b", "b", "a"))
    pair('a', pair('b', pair('a', nil)))
    >>> compress(nil)
    nil
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Rotate a List

*Standard · about 10 minutes · [`p07_rotate_a_list.py`](p07_rotate_a_list.py)*

`rotate(s, k)` returns the list `s` rotated to the left by `k` positions:
the first `k` items move to the end, and they keep their order.

- If `k` is negative, the list is rotated to the right by -`k` positions:
  the last items move to the front.
- `k` may be larger than the number of items. Rotating a list of `n` items
  by `n` positions gives the list as it was, so rotating by `n` + 1
  positions is the same as rotating by 1.

The function returns a new list and does not change `s`. `k` may be a very
large integer.

```python
def rotate(s, k):
    """Return the list s rotated to the left by k positions.

    >>> rotate([1, 2, 3, 4, 5], 2)
    [3, 4, 5, 1, 2]
    >>> rotate([1, 2, 3, 4, 5], -1)
    [5, 1, 2, 3, 4]
    >>> rotate([1, 2, 3], 7)
    [2, 3, 1]
    >>> rotate([], 3)
    []
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Interleave Two Lists

*Standard · about 12 minutes · [`p08_interleave_two_lists.py`](p08_interleave_two_lists.py)*

`interleave(s, t)` returns the list that takes its items in turn from the
lists `s` and `t`: the first item of `s`, the first item of `t`, the second
item of `s`, the second item of `t`, and so on.

The two lists may have different lengths. When one of them has no more
items, the remaining items of the other one follow, in their order.

The function returns a new list and changes neither `s` nor `t`. The lists
of the hidden tests have at most 150 items each.

```python
def interleave(s, t):
    """Return the list that takes its items in turn from the lists s and t.

    >>> interleave([1, 2, 3], ["a", "b", "c"])
    [1, 'a', 2, 'b', 3, 'c']
    >>> interleave([1, 2, 3, 4, 5], [10, 20])
    [1, 10, 2, 20, 3, 4, 5]
    >>> interleave([], [10, 20])
    [10, 20]
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. Abbreviations

*Standard · about 12 minutes · [`p09_abbreviations.py`](p09_abbreviations.py)*

A long word is sometimes shortened to its first letter, the number of
letters that are left out, and its last letter: "internationalization"
becomes "i18n", because 18 letters stand between the "i" and the "n".

- `short_form(word)` returns this short form of the string `word`, which has
  at least 3 characters.
- `abbreviate(text, limit)` returns the string `text` in which every word
  with more than `limit` characters is replaced by its short form. The other
  words stay as they are. `limit` is at least 2.

A word is a run of characters without a space. The words of `text` are
separated by one or more spaces, and `text` may begin or end with spaces. In
the result the words are separated by exactly one space, and there is no
space at either end.

```python
def short_form(word):
    """Return the first character of word, the number of characters between the
    first and the last one, and the last character, as one string.

    >>> short_form("internationalization")
    'i18n'
    >>> short_form("localization")
    'l10n'
    >>> short_form("cat")
    'c1t'
    """
    "*** YOUR CODE HERE ***"


def abbreviate(text, limit):
    """Return text with every word of more than limit characters in its short form.

    >>> abbreviate("internationalization and localization of software", 10)
    'i18n and l10n of software'
    >>> abbreviate("to be or not to be", 2)
    'to be or n1t to be'
    >>> abbreviate("   a   list of    words ", 3)
    'a l2t of w3s'
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: The Longest Run

*Standard · about 12 minutes · [`p10_find_and_fix_the_longest_run.py`](p10_find_and_fix_the_longest_run.py)*

A *run* in a list is a stretch of equal items that stand next to each other.
The list `[1, 1, 2, 2, 2, 3]` has three runs, of the lengths 2, 3, and 1.

`longest_run(s)` is supposed to return the length of the longest run in the
list `s`, and 0 for the empty list.

```python
def longest_run(s):
    best, current = 0, 0
    for k in range(len(s)):
        if k > 0 and s[k] == s[k - 1]:
            current = current + 1
        else:
            best = max(best, current)
            current = 1
    return best
```

The function has a bug. Do two things.

1. Bind the name `counterexample` to a list for which `longest_run` returns
   the wrong answer. For many lists the function is right, so choose with
   care.
2. Write `fixed_longest_run(s)`, which returns the correct answer for every
   list `s`.

```python
counterexample = [1, 1, 2, 2, 2, 3]


def fixed_longest_run(s):
    """Return the length of the longest run of equal neighbours in the list s.

    >>> fixed_longest_run([1, 1, 2, 2, 2, 3])
    3
    >>> fixed_longest_run([4, 5, 6])
    1
    >>> fixed_longest_run([])
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. Run-Length Encoding

*Intermediate · about 20 minutes · [`p11_run_length_encoding.py`](p11_run_length_encoding.py)*

A sequence with long runs of equal items can be written in less space:
write each run once, together with its length. This is called run-length
encoding.

- `encode(s)` takes a list or a string and returns a list of tuples
  `(item, count)`, one for each run of equal neighbours, in the order of the
  runs.
- `decode(runs)` takes such a list of tuples and returns the list of the
  items that it stands for. Every count is 1 or more.
- `compact(text)` returns the string `text` with each run of a character
  written as the character and the length of the run. The length is left out
  if it is 1. `text` contains no digits.

The sequences of the hidden tests have at most 3000 items.

```python
# Define your helper functions here.


def encode(s):
    """Return the list of the tuples (item, count) for the runs of the sequence s.

    >>> encode([1, 1, 1, 2, 3, 3])
    [(1, 3), (2, 1), (3, 2)]
    >>> encode("aabccaaa")
    [('a', 2), ('b', 1), ('c', 2), ('a', 3)]
    >>> encode([])
    []
    """
    "*** YOUR CODE HERE ***"


def decode(runs):
    """Return the list of the items that the list of tuples (item, count) stands for.

    >>> decode([(1, 3), (2, 1), (3, 2)])
    [1, 1, 1, 2, 3, 3]
    >>> decode([("a", 2), ("b", 1)])
    ['a', 'a', 'b']
    >>> decode([])
    []
    """
    "*** YOUR CODE HERE ***"


def compact(text):
    """Return text with each run of a character as the character and its length.

    >>> compact("aaabccdddd")
    'a3bc2d4'
    >>> compact("abc")
    'abc'
    >>> compact("")
    ''
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. Folding from Both Sides

*Intermediate · about 20 minutes · [`p12_folding_from_both_sides.py`](p12_folding_from_both_sides.py)*

The function `reduce_list` of the lecture combines the items of a list from
left to right. The items can also be combined from right to left, as the
procedure `accumulate` of SICP does. Write both, for a function `combine` of
two arguments, a list `s` with the items x0, x1, ..., xn, and a value
`start`:

- `fold_left(combine, s, start)` returns
  `combine(...combine(combine(start, x0), x1)..., xn)`.
- `fold_right(combine, s, start)` returns
  `combine(x0, combine(x1, ...combine(xn, start)...))`.

For the empty list both return `start`. With the function `sub` of the
module `operator`, which subtracts, `fold_left(sub, [1, 2, 3], 0)` is
((0 - 1) - 2) - 3 = -6, and `fold_right(sub, [1, 2, 3], 0)` is
1 - (2 - (3 - 0)) = 2.

Then write three functions whose bodies are a single `return` statement with
a call of a fold. Do not use a loop, a comprehension, or a slice in them:
let the fold do the work.

- `reverse_left(s)` returns the list `s` in the opposite order, with
  `fold_left`.
- `reverse_right(s)` returns the same list, with `fold_right`.
- `map_fold(f, s)` returns the list of `f(x)` for every item `x` of `s`, in
  order, with either fold.

The lists of the hidden tests have at most 300 items.

```python
from operator import sub


def fold_left(combine, s, start):
    """Combine start with the items of the list s, from left to right.

    >>> fold_left(sub, [1, 2, 3], 0)
    -6
    >>> fold_left(sub, [], 10)
    10
    """
    "*** YOUR CODE HERE ***"


def fold_right(combine, s, start):
    """Combine the items of the list s with start, from right to left.

    >>> fold_right(sub, [1, 2, 3], 0)
    2
    >>> fold_right(sub, [], 10)
    10
    """
    "*** YOUR CODE HERE ***"


def reverse_left(s):
    """Return the list s in the opposite order, with fold_left.

    >>> reverse_left([1, 2, 3])
    [3, 2, 1]
    """
    "*** YOUR CODE HERE ***"


def reverse_right(s):
    """Return the list s in the opposite order, with fold_right.

    >>> reverse_right([1, 2, 3])
    [3, 2, 1]
    """
    "*** YOUR CODE HERE ***"


def map_fold(f, s):
    """Return the list of f(x) for every item x of the list s, with a fold.

    >>> map_fold(abs, [-1, 2, -3])
    [1, 2, 3]
    >>> map_fold(abs, [])
    []
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. Merging Intervals

*Intermediate · about 22 minutes · [`p13_merging_intervals.py`](p13_merging_intervals.py)*

An interval of numbers is written as a tuple `(low, high)` with
`low` <= `high`. It contains every number from `low` to `high`, both ends
included. Two intervals *overlap* if some number is in both of them: `(1, 3)`
and `(3, 5)` overlap, because both contain 3, and `(1, 3)` and `(4, 5)` do
not.

`merge_intervals(intervals)` takes a list of intervals in any order. It
joins the intervals that overlap, until no two intervals overlap any more,
and returns the list of the intervals that are left, ordered by their lower
ends.

For example, `(1, 3)` and `(2, 6)` are joined to `(1, 6)`. If `(5, 8)` is in
the list as well, the three become `(1, 8)`.

A hint: `sorted` returns a list of tuples in the order of their first
parts, and tuples with the same first part in the order of their second
parts. The lists of the hidden tests have at most 300 intervals.

```python
# Define your helper functions here.


def merge_intervals(intervals):
    """Return the list of the joined intervals, ordered by their lower ends.

    >>> merge_intervals([(1, 3), (8, 10), (2, 6), (15, 18)])
    [(1, 6), (8, 10), (15, 18)]
    >>> merge_intervals([(1, 3), (3, 5)])
    [(1, 5)]
    >>> merge_intervals([(4, 5), (1, 3)])
    [(1, 3), (4, 5)]
    >>> merge_intervals([])
    []
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. Tables of Numbers

*Intermediate · about 25 minutes · [`p14_tables_of_numbers.py`](p14_tables_of_numbers.py)*

A table of numbers with `m` rows and `n` columns is stored as a list of `m`
rows. Each row is a list of `n` numbers. The table

```text
1 2 3
4 5 6
```

is the list `[[1, 2, 3], [4, 5, 6]]`. Mathematics calls such a table a
matrix, and a single list of numbers a vector. Write four functions.

- `dot_product(v, w)` takes two lists of numbers of the same length and
  returns the sum of the products `v[k] * w[k]`.
- `transpose(m)` returns the table whose rows are the columns of the table
  `m`: the item in row `i` and column `j` of the result is the item in row
  `j` and column `i` of `m`.
- `matrix_times_vector(m, v)` returns the list whose item `i` is the dot
  product of row `i` of `m` and the list `v`. `v` has as many items as `m`
  has columns.
- `matrix_times_matrix(a, b)` returns the table whose item in row `i` and
  column `j` is the dot product of row `i` of `a` and column `j` of `b`. `a`
  has as many columns as `b` has rows.

Every table has at least one row and at least one column. The functions
return new lists, in which every row is a list, and they change none of
their arguments.

```python
# Define your helper functions here.


def dot_product(v, w):
    """Return the sum of the products v[k] * w[k] of two lists of the same length.

    >>> dot_product([1, 2, 3], [4, 5, 6])
    32
    >>> dot_product([2], [5])
    10
    """
    "*** YOUR CODE HERE ***"


def transpose(m):
    """Return the table whose rows are the columns of the table m.

    >>> transpose([[1, 2, 3], [4, 5, 6]])
    [[1, 4], [2, 5], [3, 6]]
    >>> transpose([[7, 8]])
    [[7], [8]]
    """
    "*** YOUR CODE HERE ***"


def matrix_times_vector(m, v):
    """Return the list of the dot products of the rows of the table m with v.

    >>> matrix_times_vector([[1, 2, 3], [4, 5, 6]], [1, 0, 2])
    [7, 16]
    """
    "*** YOUR CODE HERE ***"


def matrix_times_matrix(a, b):
    """Return the table of the dot products of the rows of a with the columns of b.

    >>> matrix_times_matrix([[1, 2], [3, 4]], [[5, 6], [7, 8]])
    [[19, 22], [43, 50]]
    >>> matrix_times_matrix([[1, 2, 3]], [[1], [0], [2]])
    [[7]]
    """
    "*** YOUR CODE HERE ***"
```

---

## P15. Merge Sort on Linked Lists

*Challenging · about 35 minutes · [`p15_merge_sort_on_linked_lists.py`](p15_merge_sort_on_linked_lists.py)*

Sort a linked list of numbers with the merge sort algorithm.

- `merge(s, t)` takes two linked lists whose numbers are in increasing
  order, and returns one linked list with all the items of both, in
  increasing order. A number may occur more than once, and then it occurs
  as often in the result.
- `merge_sort(s)` returns a linked list with the items of the linked list
  `s` in increasing order. A list with fewer than two items is sorted
  already. A longer list is split into two halves, each half is sorted, and
  the two sorted halves are merged.

The lists that the functions receive may be long, up to 2000 items, and two
things follow from that.

- A function that calls itself once for every item of a list runs out of
  frames. Walk down the lists with loops. A loop builds a linked list from
  its last item to its first, so you may have to reverse a list at the end.
  `merge_sort` may call itself, because each call works on a list of half
  the length.
- A method that compares every item with every other item does far too much
  work. Some hidden tests count how often two items are compared. For a
  list of 2000 items merge sort needs about 20000 comparisons, and the tests
  allow 100000. A method that puts one item after the other into its place
  needs about a million.

Work with `pair`, `first`, `rest`, `nil`, and `is_nil`. The examples build
their lists with `llist`, which your own code may not use.

**Restrictions**

- Work on linked lists with `pair`, `first`, `rest`, `nil`, and `is_nil`: no Python lists, no indexing or slicing, no `for` and no comprehensions, and no `llist` or `to_list`.

```python
from sicp import pair, first, rest, nil, is_nil


# Define your helper functions here.


def merge(s, t):
    """Return the sorted linked list of all the items of the sorted lists s and t.

    >>> from sicp import llist
    >>> merge(llist(1, 4, 6), llist(2, 3, 9))
    pair(1, pair(2, pair(3, pair(4, pair(6, pair(9, nil))))))
    >>> merge(llist(1, 2), nil)
    pair(1, pair(2, nil))
    >>> merge(llist(5, 5), llist(5))
    pair(5, pair(5, pair(5, nil)))
    """
    "*** YOUR CODE HERE ***"


def merge_sort(s):
    """Return the linked list of the items of s in increasing order.

    >>> from sicp import llist
    >>> merge_sort(llist(3, 1, 4, 1, 5, 9, 2, 6))
    pair(1, pair(1, pair(2, pair(3, pair(4, pair(5, pair(6, pair(9, nil))))))))
    >>> merge_sort(llist(2, 1))
    pair(1, pair(2, nil))
    >>> merge_sort(nil)
    nil
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. Eight Queens

*Challenging · about 40 minutes · [`p16_eight_queens.py`](p16_eight_queens.py)*

A queen on a chessboard attacks every square in her row, in her column, and
on her two diagonals. The eight queens puzzle asks for all the ways to put
eight queens on a board of 8 rows and 8 columns so that no queen attacks
another one. The same can be asked for `n` queens on a board of `n` rows and
`n` columns.

No two queens may stand in the same column, so a placement of queens in the
first `k` columns is written as a list of `k` row numbers: item `c` of the
list is the row of the queen in column `c`. Rows and columns are numbered
from 0. For `n` = 4 the list `[1, 3, 0, 2]` is a solution:

```text
. . Q .
Q . . .
. . . Q
. Q . .
```

Write two functions.

- `is_safe(rows, row)` takes a placement `rows` of queens in the first `k`
  columns and a row number. It returns `True` if a queen in the next column,
  column `k`, at the row `row` is attacked by none of the queens of `rows`,
  and `False` otherwise.
- `queens(n)` returns the list of all solutions for `n` queens, in any
  order. Each solution is a list of `n` row numbers. `n` is 1 or more.

Build the solutions column by column, as the nested mappings of the lecture
do. Start with the only placement for no columns, the empty list. Then, for
each column, extend every placement by every row that is safe. The hidden
tests use boards with up to 6 rows, and the board with 8 rows. Trying all
the 16777216 lists of 8 row numbers is too slow.

```python
# Define your helper functions here.


def is_safe(rows, row):
    """Return True if a queen at row in the next column is attacked by no queen of rows.

    >>> is_safe([], 2)
    True
    >>> is_safe([1, 3], 0)
    True
    >>> is_safe([1, 3], 3)
    False
    >>> is_safe([1, 3], 2)
    False
    """
    "*** YOUR CODE HERE ***"


def queens(n):
    """Return the list of all placements of n queens on a board of n rows and n
    columns in which no queen attacks another one.

    >>> sorted(queens(4))
    [[1, 3, 0, 2], [2, 0, 3, 1]]
    >>> queens(1)
    [[0]]
    >>> queens(3)
    []
    >>> len(queens(6))
    4
    """
    "*** YOUR CODE HERE ***"
```

---

## P17. Write the Tests: The Second Largest Value

*Standard · about 15 minutes · [`p17_write_the_tests_the_second_largest_value.py`](p17_write_the_tests_the_second_largest_value.py)*

Somebody has written a function `second_largest(items)`. It takes a list
of integers that holds at least two different values. It should return the
second largest of these values: the largest value of the list that is
smaller than its largest item. A value counts once, however often it is in
the list.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect([2, 3, 1], 2)` says: "for the list `[2, 3, 1]`, the right result
is 2". Write your tests in the body of `my_tests`, at most 5 of them.

The hidden tests try your tests on several versions of `second_largest`.
All of them are wrong: each returns a wrong result, or stops with an
error, for at least one list. Your tests *catch* a wrong version if one of
them asks for a list for which the version is wrong. You earn points for
every wrong version that your tests catch.

So do not ask which lists are typical. Ask where somebody who writes this
function could make a mistake. Think of the values of the items, of how
often a value is in the list, and of the places where the items stand.
Then put your tests there.

- The first argument of `expect` is a list of at most 6 integers that
  holds at least two different values, and the second is the right result
  for that list. A test that expects a wrong result catches nothing and
  costs points: it would reject a function that is right.
- Only your first 5 tests count. Of two tests for the same list, only the
  first counts.

```python
def expect(items, result):
    """Say that second_largest(items) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect([2, 3, 1], 2)
    [2, 3, 1] should give 2
    >>> expect([4, 9, 2], 4)
    [4, 9, 2] should give 4
    """
    print(items, "should give", result)


def my_tests():
    """Test second_largest: call expect once for each test, at most 5 times."""
    "*** YOUR CODE HERE ***"
```

---

## P18. Read and Review: The Peaks of a List

*Standard · about 15 minutes · [`p18_read_and_review_the_peaks_of_a_list.py`](p18_read_and_review_the_peaks_of_a_list.py)*

A *peak* of a list of numbers is an item that is larger than both of its
neighbours. The first item and the last item have one neighbour only, so
they are never peaks. The function `peaks` below returns a list of the
peaks of a list, in their order. It is right.

Six people have each changed `peaks`, and the results are `peaks_a` to
`peaks_f`. Each of them says: "my version returns the same results." Read
the six versions and review them. Below the functions, replace each `"?"`:

- by the string `"same"`, if the version returns the same list as `peaks`
  for every list of integers;
- by a list of integers for which the version and `peaks` return different
  lists, if it does not.

`change_a` belongs to `peaks_a`, `change_b` to `peaks_b`, and so on. Do
not change the functions.

Decide by reading first. Ask what each change does to a list with two
equal neighbours, to a short list, and at the two ends of a list. Then you
may call the functions at the prompt, to test what you think.

A list of yours has at most 6 items. A list that shows the difference but
is longer than it needs to be earns a part of the points.

```python
def peaks(items):
    """Return a list of the items that are larger than both of their neighbours.

    >>> peaks([1, 5, 2, 4, 3])
    [5, 4]
    >>> peaks([3, 2, 1])
    []
    """
    result = []
    for k in range(1, len(items) - 1):
        if items[k - 1] < items[k] and items[k] > items[k + 1]:
            result = result + [items[k]]
    return result


def peaks_a(items):
    """A changed version of peaks: the loop visits every position."""
    result = []
    for k in range(len(items)):
        if 0 < k < len(items) - 1:
            if items[k - 1] < items[k] and items[k] > items[k + 1]:
                result = result + [items[k]]
    return result


def peaks_b(items):
    """A changed version of peaks: one comprehension."""
    return [items[k] for k in range(1, len(items) - 1)
            if items[k - 1] < items[k] > items[k + 1]]


def peaks_c(items):
    """A changed version of peaks: another comparison."""
    result = []
    for k in range(1, len(items) - 1):
        if items[k - 1] < items[k] and items[k] >= items[k + 1]:
            result = result + [items[k]]
    return result


def peaks_d(items):
    """A changed version of peaks: the largest of three items."""
    result = []
    for k in range(1, len(items) - 1):
        if max(items[k - 1:k + 2]) == items[k] and items[k] != items[k + 1]:
            result = result + [items[k]]
    return result


def peaks_e(items):
    """A changed version of peaks: another end of the loop."""
    result = []
    for k in range(1, len(items) - 2):
        if items[k - 1] < items[k] and items[k] > items[k + 1]:
            result = result + [items[k]]
    return result


def peaks_f(items):
    """A changed version of peaks: another start of the loop."""
    result = []
    for k in range(len(items) - 1):
        if items[k - 1] < items[k] and items[k] > items[k + 1]:
            result = result + [items[k]]
    return result


change_a = "?"
change_b = "?"
change_c = "?"
change_d = "?"
change_e = "?"
change_f = "?"
```

---

## P19. Read and Extend: The Groups of a Table

*Intermediate · about 25 minutes · [`p19_read_and_extend_the_groups_of_a_table.py`](p19_read_and_extend_the_groups_of_a_table.py)*

The program below works on tables. A table has a tuple of column names and
a list of rows, and every row is a tuple with one value for each column.
The program asks questions about one column, makes tables from tables, and
displays a table.

Read the program. Then add one function to it,
`group_sums(table, key, value)`, which belongs to the functions that make
tables from tables. The rows of `table` that have the same value in the
column `key` are one *group*. The function returns a table with two
columns, which have the names `key` and `value`. The new table has one row
for each group, in the order in which the groups first stand in `table`.
The row holds the value that the group has in the column `key`, and then
the sum of its values in the column `value`.

For a table of players with the columns `"name"`, `"team"`, and `"points"`,
`group_sums(table, "team", "points")` is the table of the teams and the
points of each team.

- `key` and `value` are the names of two different columns of `table`, and
  the values of the column `value` are numbers. A table may have no rows,
  and the tables of the hidden tests have at most 300 rows.
- Write `group_sums` with the given functions, and do not change them. The
  hidden tests use them on the tables that `group_sums` returns. Some of
  these tests replace `make_table`, `names`, and `rows` by another
  representation of a table.

**Restrictions**

- Respect the abstraction barrier: only `make_table`, `names`, and `rows` may use `pair`, `first`, or `rest`.

```python
from sicp import pair, first, rest


# A table: a tuple of column names and a list of rows.

def make_table(column_names, row_list):
    """Return the table with these column names and these rows. (Given.)"""
    return pair(column_names, row_list)


def names(table):
    """Return the tuple of the column names of the table. (Given.)"""
    return first(table)


def rows(table):
    """Return the list of the rows of the table. (Given.)"""
    return rest(table)


# Questions about one column.

def position(table, name):
    """Return the position of the column with this name. (Given.)"""
    for k in range(len(names(table))):
        if names(table)[k] == name:
            return k


def column(table, name):
    """Return a list of the values of one column, one for each row. (Given.)"""
    k = position(table, name)
    return [row[k] for row in rows(table)]


def different(values):
    """Return a list of the different values, each where it first stands. (Given.)"""
    result = []
    for value in values:
        if value not in result:
            result = result + [value]
    return result


def is_key(table, name):
    """Return whether no two rows have the same value in this column. (Given.)"""
    return len(different(column(table, name))) == len(rows(table))


def top(table, name):
    """Return the row with the largest value in this column. (Given.)"""
    return rows(sorted_by(table, name))[-1]


# Tables from tables.

def where(table, name, test):
    """Return the table of the rows whose value in the column passes test. (Given.)"""
    k = position(table, name)
    return make_table(names(table), [row for row in rows(table) if test(row[k])])


def sorted_by(table, name):
    """Return the table with its rows in increasing order of one column. (Given.)"""
    k = position(table, name)
    result = []
    for row in rows(table):
        before = [r for r in result if r[k] <= row[k]]
        after = [r for r in result if r[k] > row[k]]
        result = before + [row] + after
    return make_table(names(table), result)


def stacked(upper, lower):
    """Return the table with the rows of upper, and then the rows of lower. (Given.)"""
    return make_table(names(upper), rows(upper) + rows(lower))


def chosen(row, places):
    """Return a tuple of the values of the row at these places. (Given.)"""
    result = ()
    for k in places:
        result = result + row[k:k + 1]
    return result


def select(table, wanted):
    """Return the table with the wanted columns only, in the wanted order. (Given.)"""
    places = [position(table, name) for name in wanted]
    return make_table(wanted, [chosen(row, places) for row in rows(table)])


def join(left, right, name):
    """Return the table of each row of left with each row of right that has the
    same value in the column name. The new table has that column once. (Given.)"""
    i, j = position(left, name), position(right, name)
    others = [k for k in range(len(names(right))) if k != j]
    new_rows = [a + chosen(b, others) for a in rows(left) for b in rows(right)
                if a[i] == b[j]]
    return make_table(names(left) + chosen(names(right), others), new_rows)


def group_sums(table, key, value):
    """Return the table of the groups that the column key makes, each with the sum
    of its values in the column value.

    >>> t = make_table(("name", "team", "points"),
    ...                [("Ada", "red", 5), ("Ben", "blue", 3), ("Cal", "red", 4)])
    >>> names(group_sums(t, "team", "points"))
    ('team', 'points')
    >>> rows(group_sums(t, "team", "points"))
    [('red', 9), ('blue', 3)]
    >>> print_table(sorted_by(group_sums(t, "team", "points"), "points"))
    team  points
    ----  ------
    blue       3
     red       9
    """
    "*** YOUR CODE HERE ***"


# The display of a table.

def width(table, name):
    """Return the number of characters that the column needs. (Given.)"""
    return max([len(name)] + [len(str(value)) for value in column(table, name)])


def line(values, widths):
    """Return a line of text: each value at the right end of its width. (Given.)"""
    cells = [" " * (w - len(str(v))) + str(v) for v, w in zip(values, widths)]
    return "  ".join(cells)


def print_table(table):
    """Display the names of the columns, a rule, and one line for each row. (Given.)"""
    widths = [width(table, name) for name in names(table)]
    print(line(names(table), widths))
    print(line(["-" * w for w in widths], widths))
    for row in rows(table):
        print(line(row, widths))
```
