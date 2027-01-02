# Week 8 Lecture Notes — Tree Recursion

> Part III · Abstraction with Data · Reading: *SICP* 1.2.2 and 2.2.2;
> *Composing Programs* 1.7 (Tree Recursion; Example: Partitions) and the
> appendix Orders of Growth; for trees, *Composing Programs*, second
> edition, 2.3.6

---

## Student route

- **Core:** draw the tree of calls of a function that calls itself twice,
  and count the calls; design such a function from a choice between cases;
  write recursions that return every possibility as a list; build trees
  with `tree`, and write recursive functions on them with `label` and
  `branches`.
- **Practice:** work through the [Week 8 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–14 are Intermediate, like Problem 3; and
  problems 15–16 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–16 when you can. Problems 17 to 19 do not
  ask for a function from a specification. In problem 17 you write the tests
  that tell a right function from wrong ones (Standard). In problem 18 you
  read several functions that were written from one specification, and you
  find the wrong ones (Standard). In problem 19 you read a program of sixty
  lines or more and add one function to it (Intermediate). The
  [examples](../examples/) are complete programs that you can run and
  change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions: [Fibonacci](../../week03/practice/README.md#p09-fibonacci)
  (Week 3, problem 9: a loop with two state variables) and
  [Ackermann's Function](../../week04/practice/README.md#p09-ackermanns-function)
  (Week 4, problem 9: a recursive definition with several cases). On the
  website, **Start over** gives the empty starter back.
- **Supporting ideas:** the exact number of calls of `fib`, the golden
  ratio, and the legend of the 64 disks are good to have seen. The method
  matters more: split by the first decision, and trust the recursive calls.
- **Lisp connection:** boxes marked *Lisp connection* show the Scheme
  procedures of SICP sections 1.2.2 and 2.2.2, from which this lecture is
  taken. They are not examined.

**Examinations.** Exam 5 takes place this week. It covers Weeks 6 and 7:
data abstraction and sequence processing. The material of this lecture is
examined in Exam 6, in Week 9.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Draw the tree of calls of a tree-recursive function, and say how many
   calls it makes and how many frames exist at one time.
2. Explain why the recursive `fib` takes exponential time, and why an
   iterative process does not.
3. Design a tree recursion that counts: split the possibilities by a first
   decision into cases that do not overlap and leave nothing out.
4. Turn a recursion that counts into one that lists, and write functions
   that return all subsets, all orders, and all sequences of moves.
5. Build a tree with `tree`, take it apart with `label` and `branches`, and
   stay above the abstraction barrier.
6. Write recursive functions on trees by combining the results for the
   branches with `sum`, `max`, or a comprehension.
7. See the tree of calls of a process as a tree of data.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | What happens when a function calls itself twice? | Draw trees of calls, count them, and write recursions that count possibilities |
| 2 | How does a recursion list every possibility? | Write functions that return all partitions, subsets, orders, and moves |
| 3 | How is data stored that has the shape of a tree? | Build trees, and write recursive functions on their labels and branches |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Processes that branch

### 1. Two calls instead of one

The Fibonacci numbers are 0, 1, 1, 2, 3, 5, 8, 13, and so on. Each number
after the first two is the sum of the two numbers before it. As a
definition:

```text
fib(0) = 0
fib(1) = 1
fib(n) = fib(n - 1) + fib(n - 2)    for n > 1
```

Week 3 computed these numbers with a loop and two names. But the definition
can also be written down as it stands:

```python
def fib(n):
    """Return the Fibonacci number at position n.

    >>> fib(6)
    8
    """
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

```python
>>> fib(6)
8
>>> [fib(k) for k in range(10)]
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

The function is correct, and the leap of faith of Week 4 shows it: assume
that `fib(n - 1)` and `fib(n - 2)` return the right numbers, and the last
line adds them as the definition says. Something is new, however. The
recursive functions of Week 4 called themselves once, and their calls
formed a chain. This one calls itself *twice*, because its definition says
so. Each of the two calls does the same, and the calls form a tree:

```text
                       fib(4)
                     /        \
                fib(3)          fib(2)
               /      \         /    \
          fib(2)     fib(1)  fib(1)  fib(0)
          /    \
     fib(1)   fib(0)
```

<!-- figure: trace
view: tree
function: fib
run: print(fib(4))
run: print(fib(5))
-->

A process of this shape is a **tree-recursive process**, and the picture is
its **tree of calls**. The words for trees are borrowed from nature, and
the tree grows downwards. The call at the top is the **root**. Below each
call hang the calls that it makes, and each of them is the top of a smaller
tree, a **branch**. A call that makes no further call is a **leaf**: here
the leaves are the calls of `fib(1)` and `fib(0)`.

Step through the figure and watch the order. Python evaluates
`fib(n - 1) + fib(n - 2)` from left to right, so it goes down the left side
of the tree first. `fib(4)` waits for `fib(3)`, which waits for `fib(2)`,
which waits for `fib(1)`. Only when a call has returned does its neighbour
to the right begin. So the frames that exist at one moment are the calls on
*one* path from the root downwards: at most 4 frames for `fib(4)`, although
the tree has 9 calls.

The substitution model shows the same process as text. Each line replaces
one call by the expression that it returns.

<!-- figure: eval
function: fib
expand: yes
expr: fib(4)
expr: fib(3)
-->

### 2. The price of the tree

How many calls does `fib(n)` make? The number of calls follows the same
recursion as the function itself: one call, and then all the calls of the
two branches.

```python
def fib_calls(n):
    """Return the number of calls that fib(n) makes, the first one included."""
    if n < 2:
        return 1
    return 1 + fib_calls(n - 1) + fib_calls(n - 2)
```

```python
>>> [fib_calls(n) for n in range(8)]
[1, 1, 3, 5, 9, 15, 25, 41]
>>> fib_calls(10)
177
>>> fib_calls(20)
21891
>>> fib_calls(25)
242785
>>> fib_calls(25) / fib_calls(24)
1.618038107551533
```

Every step from `n` to `n` + 1 multiplies the number of calls by about
1.618. A quantity that is multiplied by a constant at every step grows
**exponentially** (Week 4). For `fib(40)` the tree has 331,160,281 calls,
which is half a minute at ten million calls a second. For `fib(100)` it has
about 10²¹ calls: more than three million years.

> **Supporting.** The exact number of calls is 2 · `fib(n + 1)` - 1, and
> the factor 1.618… is the *golden ratio* φ = (1 + √5) / 2. The Fibonacci
> numbers themselves grow by this factor, so the number of steps is
> Θ(φⁿ). The space is only Θ(`n`), because the frames of one path exist at
> a time.

The tree shows where the work goes. `fib(4)` computes `fib(2)` twice. Each
time, the whole tree below `fib(2)` is computed again, because a call knows
nothing about the calls before it. In `fib(5)` the call `fib(2)` appears
three times, and in `fib(30)` it appears 514,229 times. Week 4 met the same
waste in `slow_max_digit`, where the second call was an accident and one
name repaired it. Here no single name helps: the repeated calls are spread
over the whole tree.

The loop of Week 3 has none of this waste. It keeps the last two numbers in
two names and takes `n` steps:

```python
def fib_iter(n):
    """Return the Fibonacci number at position n, with an iterative process.

    >>> fib_iter(100)
    354224848179261915075
    """
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

```python
>>> fib_iter(100)
354224848179261915075
>>> [fib_iter(k) for k in range(10)] == [fib(k) for k in range(10)]
True
```

So tree recursion is the wrong tool for the Fibonacci numbers. Why study it
then? For two reasons. The recursive `fib` is almost a copy of the
definition, so it is easy to believe; the loop is fast, but you have to
think to see that it is right. And for many problems the tree is not a
detour. The rest of this lecture is about problems whose natural
description is a tree, and about data that is a tree. Week 10 comes back to
the waste: a function can remember the values that it has already computed,
and then `fib` keeps its simple form and loses its price.

#### Try it now [Core live] — count without running (5 minutes)

`fib(5)` makes 15 calls and `fib(6)` makes 25 calls. Do not run any code.
How many calls do `fib(7)` and `fib(8)` make? And how many frames of `fib`
exist at most at one time during `fib(8)`?

<details>
<summary>Reveal solution</summary>

```python
>>> fib_calls(7)
41
>>> fib_calls(8)
67
>>> 1 + 25 + 15
41
```

A call of `fib(7)` is one call, plus all the calls of `fib(6)`, plus all the
calls of `fib(5)`: 1 + 25 + 15 = 41. In the same way `fib(8)` makes
1 + 41 + 25 = 67 calls. The longest path goes from `fib(8)` down to
`fib(1)`, one step at a time, so at most 8 frames of `fib` exist at one
time.

</details>

### 3. A choice makes a tree

Here is a problem that looks nothing like the Fibonacci numbers. A staircase
has `n` steps. You climb it by taking 1 step or 2 steps at a time. In how
many ways can you climb it? For 3 steps there are three ways: 1 + 1 + 1,
1 + 2, and 2 + 1.

Do not try to find a formula. Ask instead: *what is the first decision, and
what is left to do after it?*

- If the first move takes 1 step, a staircase of `n` - 1 steps is left.
- If the first move takes 2 steps, a staircase of `n` - 2 steps is left.

Every way to climb begins with one of these two moves, and no way begins
with both. So the number of ways is the sum of the numbers for the two
cases. Two base cases end the recursion. With 0 steps left, the climb is
complete: that is 1 way, the way that we have just finished. With fewer
than 0 steps left, the last move went too far: 0 ways.

```python
def count_stairs(n):
    """Return the number of ways to climb n steps, 1 or 2 steps at a time.

    >>> count_stairs(3)
    3
    >>> count_stairs(10)
    89
    """
    if n == 0:
        return 1
    if n < 0:
        return 0
    return count_stairs(n - 1) + count_stairs(n - 2)
```

```python
>>> [count_stairs(n) for n in range(1, 9)]
[1, 2, 3, 5, 8, 13, 21, 34]
```

The Fibonacci numbers again, and this time we did not have to know them.
This way of thinking is the method of this hour.

> **How to design a recursion that counts**
>
> 1. Find the first decision.
> 2. Write one case for every way to make it. The cases must not overlap,
>    and together they must cover every possibility.
> 3. In each case, describe what is left as a smaller problem of the same
>    kind. That is a recursive call.
> 4. Add the results of the cases.
> 5. Write the base cases: a problem that is solved counts 1, and a problem
>    that cannot be solved any more counts 0.

A harder example is the number of **partitions** of an integer. A partition
of `n` is a way to write `n` as a sum of positive integers, where the order
of the parts does not matter: 2 + 1 + 1 and 1 + 2 + 1 are the same
partition. We count the partitions of `n` whose parts are at most `m`. The
number 6 has nine partitions with parts up to 4:

```text
4 + 2            3 + 3              2 + 2 + 2
4 + 1 + 1        3 + 2 + 1          2 + 2 + 1 + 1
                 3 + 1 + 1 + 1      2 + 1 + 1 + 1 + 1
                                    1 + 1 + 1 + 1 + 1 + 1
```

The order does not matter, so the first decision cannot be "the first
part". It is a decision about the largest allowed part, `m`:

- The partition uses `m` at least once. Take one `m` away: a partition of
  `n` - `m` is left, with parts up to `m`, because `m` may be used again.
- The partition does not use `m` at all. Then it is a partition of `n` with
  parts up to `m` - 1.

In the table above, the first column is the first case, and the other
columns are the second.

```python
def count_partitions(n, m):
    """Return the number of ways to write n as a sum of positive integers
    that are at most m. The order of the parts does not matter.

    >>> count_partitions(6, 4)
    9
    """
    if n == 0:
        return 1
    if n < 0 or m == 0:
        return 0
    return count_partitions(n - m, m) + count_partitions(n, m - 1)
```

```python
>>> count_partitions(6, 4)
9
>>> count_partitions(4, 2)
3
>>> count_partitions(5, 5)
7
>>> count_partitions(20, 20)
627
```

The base cases follow rule 5. If nothing is left of `n`, the sum is
complete: 1 way. If `n` is negative, the last part was too large, and if no
part is allowed any more while `n` is still positive, the sum cannot be
completed: 0 ways. The order of the tests matters: `n == 0` comes first,
because a complete sum counts even when `m` has reached 0.

<!-- figure: trace
view: tree
function: count_partitions
run: print(count_partitions(4, 2))
run: print(count_partitions(5, 3))
-->

In the figure every left branch uses one more `m`, and every right branch
gives `m` up. Every leaf is one of the base cases, and the leaves that
return 1 are the partitions.

#### Try it now [Core live] — two recursions that count (8 minutes)

Use the five steps.

- `count_stairs3(n)` returns the number of ways to climb `n` steps when a
  move takes 1, 2, or 3 steps.
- `count_paths(rows, columns)` returns the number of paths from the top
  left square to the bottom right square of a board with the given numbers
  of rows and columns. A path moves one square to the right or one square
  down at a time. Both numbers are at least 1.

<details>
<summary>Reveal solution</summary>

```python
def count_stairs3(n):
    """Return the number of ways to climb n steps, 1, 2, or 3 steps at a time.

    >>> count_stairs3(3)
    4
    >>> count_stairs3(10)
    274
    """
    if n == 0:
        return 1
    if n < 0:
        return 0
    return count_stairs3(n - 1) + count_stairs3(n - 2) + count_stairs3(n - 3)

def count_paths(rows, columns):
    """Return the number of paths from the top left to the bottom right
    square of a board, moving right or down.

    >>> count_paths(2, 2)
    2
    >>> count_paths(3, 3)
    6
    >>> count_paths(3, 7)
    28
    """
    if rows == 1 or columns == 1:
        return 1
    return count_paths(rows - 1, columns) + count_paths(rows, columns - 1)
```

In `count_paths` the first decision is the first move. After a move down, a
board with one row less is left; after a move to the right, a board with
one column less. On a board with one row or one column only one path is
left, the straight one.

</details>

### 4. Counting change

The best known tree recursion of SICP counts the ways to change an amount
of money. In how many ways can 100 cents be paid with coins of 50, 25, 10,
5, and 1 cent? The order of the coins does not matter, so this is the
problem of the partitions, with a given set of parts instead of 1 to `m`.

The kinds of coins are a tuple. The decision is about the first kind:

- A payment that uses the first kind of coin at least once: take one such
  coin away, and pay the rest with the same kinds.
- A payment that does not use the first kind: pay the whole amount with
  the other kinds, `coins[1:]`.

```python
def count_change(amount, coins):
    """Return the number of ways to pay amount with coins of the given kinds.

    coins is a tuple of different positive integers.

    >>> count_change(100, (50, 25, 10, 5, 1))
    292
    """
    if amount == 0:
        return 1
    if amount < 0 or len(coins) == 0:
        return 0
    with_first = count_change(amount - coins[0], coins)
    without_first = count_change(amount, coins[1:])
    return with_first + without_first
```

```python
>>> count_change(100, (50, 25, 10, 5, 1))
292
>>> count_change(11, (10, 5, 1))
4
>>> count_change(100, (50, 10, 5, 1))
158
```

The four ways to pay 11 are 10 + 1, 5 + 5 + 1, 5 + 1 + … + 1, and eleven
coins of 1. The last line counts the ways to pay 100 dollars with the coins
of Taiwan.

Nobody would find the number 292 by listing the payments. The program found
it with a few lines that say, in the end, only one thing: a payment either
uses the first kind of coin or it does not. The same function counts
partitions, because a partition of `n` with parts up to `m` is a payment of
`n` with the coins `m`, `m` - 1, …, 1:

```python
>>> count_change(6, (4, 3, 2, 1)) == count_partitions(6, 4)
True
```

> **Lisp connection.** This is the procedure of SICP section 1.2.2, almost
> word for word:
>
> ```scheme
> (define (count-change amount) (cc amount 5))
>
> (define (cc amount kinds-of-coins)
>   (cond ((= amount 0) 1)
>         ((or (< amount 0) (= kinds-of-coins 0)) 0)
>         (else (+ (cc amount
>                      (- kinds-of-coins 1))
>                  (cc (- amount
>                         (first-denomination kinds-of-coins))
>                      kinds-of-coins)))))
> ```
>
> In 1.2.2 the book has no lists yet, so the kinds of coins are a number
> from 5 down to 0, and a second procedure, `first-denomination`, returns
> the value of each kind. Our tuple does both jobs: `coins[0]` is the first
> denomination, and `coins[1:]` are the kinds that are left. Exercise 2.19
> of SICP rewrites `cc` with a list of coins in the same way.

#### Try it now [Core live] — every coin once (7 minutes)

You have one coin of each kind, and no more. `count_exact(amount, coins)`
returns the number of ways to pay `amount` when every coin of the tuple
`coins` may be used at most once. With the coins 1, 2, 3, 4, and 5, the
amount 6 can be paid in three ways: 1 + 5, 2 + 4, and 1 + 2 + 3.

Change one of the two recursive calls of `count_change`.

<details>
<summary>Reveal solution</summary>

```python
def count_exact(amount, coins):
    """Return the number of ways to pay amount when each coin of the tuple
    coins may be used at most once.

    >>> count_exact(6, (1, 2, 3, 4, 5))
    3
    >>> count_exact(10, (5, 5, 5))
    3
    >>> count_exact(1, (2, 3))
    0
    """
    if amount == 0:
        return 1
    if amount < 0 or len(coins) == 0:
        return 0
    with_first = count_exact(amount - coins[0], coins[1:])
    without_first = count_exact(amount, coins[1:])
    return with_first + without_first
```

A coin that has been used is gone, so the first call passes `coins[1:]`
too. Both calls now work on a shorter tuple: every coin is decided once,
taken or not taken. Three coins of 5 pay 10 in three ways, because the
coins are three different things, even if their values are equal.

</details>

---

## Hour 2 — From counting to listing

The functions of Hour 1 answer "how many?". Often we want more: the
possibilities themselves, every one of them. The recursion stays the same.
Only the values change, from numbers to lists.

### 5. A list of ways

`count_stairs(3)` returns 3. Which three ways are they? Let a **way** be the
list of its moves: `[1, 2]` means one step, then two steps. The new function
returns the list of all ways.

```python
def stair_ways(n):
    """Return the list of all ways to climb n steps, 1 or 2 steps at a time.

    A way is the list of its moves.

    >>> stair_ways(3)
    [[1, 1, 1], [1, 2], [2, 1]]
    """
    if n == 0:
        return [[]]
    if n < 0:
        return []
    with_one = [[1] + way for way in stair_ways(n - 1)]
    with_two = [[2] + way for way in stair_ways(n - 2)]
    return with_one + with_two
```

```python
>>> stair_ways(3)
[[1, 1, 1], [1, 2], [2, 1]]
>>> stair_ways(4)
[[1, 1, 1, 1], [1, 1, 2], [1, 2, 1], [2, 1, 1], [2, 2]]
>>> len(stair_ways(10)) == count_stairs(10)
True
```

Put the two functions side by side. Every line of `count_stairs` has a
partner.

| | `count_stairs` | `stair_ways` |
|---|---|---|
| The climb is complete | `return 1` | `return [[]]` |
| The last move went too far | `return 0` | `return []` |
| The first move is 1 | `count_stairs(n - 1)` | `[1]` in front of every way for `n - 1` |
| The first move is 2 | `count_stairs(n - 2)` | `[2]` in front of every way for `n - 2` |
| Both cases together | `+` on numbers | `+` on lists |

The leap of faith is the same as before. Assume that `stair_ways(n - 1)`
returns every way to climb `n` - 1 steps. Each of them becomes a way to
climb `n` steps when a move of 1 is put in front of it. The comprehension
does that for every way.

The two base cases deserve a second look, because they are the usual place
for a mistake.

- `[]` is the empty list of ways: there is **no** way.
- `[[]]` is a list that holds **one** way, and this way has no moves. With 0
  steps left there is exactly one thing to do, namely nothing.

Their lengths are 0 and 1, the two numbers that `count_stairs` returns in
the same places. If the first base case returned `[]`, the comprehensions
would find no way to put a move in front of, and every result would be
empty.

#### Try it now [Core live] — no way, or the empty way (5 minutes)

Predict each value. The difference between `[]` and `[[]]` decides all of
them.

<details>
<summary>Reveal solution</summary>

```python
>>> len([])
0
>>> len([[]])
1
>>> [[1] + way for way in [[]]]
[[1]]
>>> [[1] + way for way in []]
[]
>>> [[1] + way for way in [[2], [3, 4]]]
[[1, 2], [1, 3, 4]]
>>> [] + [[]]
[[]]
```

A comprehension makes one item for every item of the list that it walks
through. The list `[[]]` has one item, so the result has one item,
`[1] + []`. The list `[]` has no item, so the result is empty. In the last
line `+` joins a list of no ways and a list of one way.

</details>

The same change turns `count_partitions` into a function that returns the
partitions, and `count_change` into one that returns the payments.

```python
def partitions(n, m):
    """Return the list of all partitions of n with parts that are at most m.

    A partition is the list of its parts, the largest part first.

    >>> partitions(4, 2)
    [[2, 2], [2, 1, 1], [1, 1, 1, 1]]
    """
    if n == 0:
        return [[]]
    if n < 0 or m == 0:
        return []
    with_m = [[m] + p for p in partitions(n - m, m)]
    without_m = partitions(n, m - 1)
    return with_m + without_m
```

```python
>>> partitions(5, 3)
[[3, 2], [3, 1, 1], [2, 2, 1], [2, 1, 1, 1], [1, 1, 1, 1, 1]]
>>> len(partitions(6, 4)) == count_partitions(6, 4)
True
```

Only the case that uses `m` puts something in front. The other case decides
*not* to use `m`, so its partitions are passed on as they are.

<!-- figure: trace
view: tree
function: stair_ways
run: print(stair_ways(3))
run: print(stair_ways(4))
-->

#### Try it now [Core live] — the payments themselves (8 minutes)

Write `change_ways(amount, coins)`. It returns the list of all ways to pay
`amount` with coins of the kinds in the tuple `coins`. A way is the list of
its coins, in the order of the tuple. Start from `count_change` and change
it line by line, as the table above shows.

<details>
<summary>Reveal solution</summary>

```python
def change_ways(amount, coins):
    """Return the list of all ways to pay amount with coins of the given kinds.

    >>> change_ways(11, (10, 5, 1))[:2]
    [[10, 1], [5, 5, 1]]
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
```

```python
>>> len(change_ways(100, (50, 25, 10, 5, 1)))
292
>>> change_ways(7, (5, 2, 1))[:3]
[[5, 2], [5, 1, 1], [2, 2, 2, 1]]
```

The amount 3 cannot be paid with coins of 5 and 2. The result is then `[]`,
the list of no ways. It is not an error, and it is not `[[]]`.

</details>

### 6. In or out: subsets

A **subset** of a list takes some of its items and leaves the others out.
The list `[1, 2, 3]` has eight subsets, the empty one and the whole list
among them. Here the first decision is about the first item: is it in the
subset, or out?

- Out: the subset is a subset of the rest of the list.
- In: the subset is the first item, followed by a subset of the rest.

Both cases need the subsets of the rest. Week 4 gave the rule for that:
*when a function needs the value of a recursive call twice, call once and
name the value.*

```python
def subsets(s):
    """Return the list of all subsets of the list s. A subset is a list.

    >>> subsets([1, 2, 3])
    [[], [3], [2], [2, 3], [1], [1, 3], [1, 2], [1, 2, 3]]
    """
    if len(s) == 0:
        return [[]]
    without_first = subsets(s[1:])
    with_first = [[s[0]] + t for t in without_first]
    return without_first + with_first
```

```python
>>> subsets([1, 2, 3])
[[], [3], [2], [2, 3], [1], [1, 3], [1, 2], [1, 2, 3]]
>>> subsets([])
[[]]
>>> [len(subsets(list(range(n)))) for n in range(6)]
[1, 2, 4, 8, 16, 32]
```

The empty list has one subset, itself: the base case is `[[]]` again. Every
further item doubles the number of subsets, so a list of `n` items has 2ⁿ of
them.

<!-- figure: trace
function: subsets
run: print(subsets([1, 2, 3]))
run: print(subsets(["a", "b"]))
-->

Step through the figure. `subsets` calls itself once, so its calls form a
chain of four frames, not a tree. The doubling happens on the way back:
each frame returns a list twice as long as the one that it received. The
*result* grows exponentially, although the *number of calls* is only
`n` + 1. Had we written `subsets(s[1:])` in both places, the function would
return the same list after 2ⁿ⁺¹ - 1 calls.

> **Lisp connection.** This function is Exercise 2.32 of SICP. The book
> gives the procedure with a hole and asks for the missing expression and
> for "a clear explanation of why it works":
>
> ```scheme
> (define (subsets s)
>   (if (null? s)
>       (list nil)
>       (let ((rest (subsets (cdr s))))
>         (append rest (map <??> rest)))))
> ```
>
> `(list nil)` is our `[[]]`, the `let` names the value of the one recursive
> call, and `append` is our `+`. The missing expression is a `lambda` that
> puts the first item in front, which is what our comprehension does.

### 7. Many cases: orders

In how many orders can three people stand in a line? An order of the items
of a list is called a **permutation** of the list. The first decision is:
*who comes first?* This time there are not two cases but one case for every
item. For each choice of the first item, the rest of the line is a
permutation of the other items.

```python
def without(s, x):
    """Return the list of the items of s that are not equal to x."""
    return [y for y in s if y != x]

def permutations(s):
    """Return the list of all orders of the items of the list s.

    No two items of s are equal.

    >>> permutations([1, 2, 3])
    [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    """
    if len(s) == 0:
        return [[]]
    return [[x] + p for x in s for p in permutations(without(s, x))]
```

```python
>>> permutations(["a", "b"])
[['a', 'b'], ['b', 'a']]
>>> len(permutations([1, 2, 3, 4]))
24
>>> [len(permutations(list(range(n)))) for n in range(7)]
[1, 1, 2, 6, 24, 120, 720]
```

The comprehension has two `for` clauses (Week 7). The first one walks
through the cases, and the second one walks through the results of the
recursive call for that case. With two cases we wrote two comprehensions
and a `+`. With one case for every item, the first `for` clause does the
work of the `+`.

The tree of calls of `permutations([1, 2, 3])` has three branches at the
top, then two, then one. A list of `n` items has `n` · (`n` - 1) · … · 1
orders, the factorial of `n`. This number grows even faster than 2ⁿ: ten
items have 3,628,800 orders.

> **Lisp connection.** SICP section 2.2.3 has the same procedure. `flatmap`
> joins the lists that the cases return, and `remove` is our `without`:
>
> ```scheme
> (define (permutations s)
>   (if (null? s)
>       (list nil)
>       (flatmap (lambda (x)
>                  (map (lambda (p) (cons x p))
>                       (permutations (remove x s))))
>                s)))
> ```

#### Try it now [Core live] — strings of bits (7 minutes)

A bit is the character `"0"` or `"1"`. Write `bit_strings(n)`, which returns
the list of all strings of `n` bits, in increasing order: for `n` = 2 it
returns `['00', '01', '10', '11']`. Ask the question of this hour: what is
the first decision? And think about the base case: how many strings of 0
bits are there?

<details>
<summary>Reveal solution</summary>

```python
def bit_strings(n):
    """Return the list of all strings of n bits, in increasing order.

    >>> bit_strings(2)
    ['00', '01', '10', '11']
    >>> bit_strings(0)
    ['']
    >>> len(bit_strings(10))
    1024
    """
    if n == 0:
        return [""]
    shorter = bit_strings(n - 1)
    return ["0" + s for s in shorter] + ["1" + s for s in shorter]
```

The first decision is the first bit. There is one string of 0 bits, the
empty string, so the base case is `[""]`: a list of one string, as `[[]]`
is a list of one list. The recursive call is made once and named.

</details>

### 8. One solution with many moves: the Towers of Hanoi

A puzzle has three pegs and `n` disks of different sizes. At the start all
disks sit on peg 1, the largest at the bottom. The task is to move the
tower to peg 3. Only one disk moves at a time, from the top of one peg to
the top of another, and a disk never lies on a smaller disk.

```text
     |            |            |
    [1]           |            |
   [ 2 ]          |            |
  [  3  ]         |            |
 ─────────    ─────────    ─────────
   peg 1        peg 2        peg 3
```

Try to plan the moves for three disks, and you will soon lose the thread.
Now take the leap of faith. *Assume that we can already move a tower of
`n` - 1 disks from any peg to any other peg.* Then a tower of `n` disks is
easy:

1. Move the `n` - 1 smaller disks from the start peg to the spare peg.
2. Move the largest disk from the start peg to the end peg.
3. Move the `n` - 1 smaller disks from the spare peg to the end peg.

Steps 1 and 3 are legal, because the largest disk lies below all the
others and never gets in their way. A tower of 0 disks needs no move.

```python
def hanoi(n, start, end):
    """Return the list of moves that take n disks from peg start to peg end.

    The pegs have the numbers 1, 2, and 3. A move is a tuple (from, to).

    >>> hanoi(2, 1, 3)
    [(1, 2), (1, 3), (2, 3)]
    """
    if n == 0:
        return []
    spare = 6 - start - end
    before = hanoi(n - 1, start, spare)
    after = hanoi(n - 1, spare, end)
    return before + [(start, end)] + after
```

```python
>>> hanoi(1, 1, 3)
[(1, 3)]
>>> hanoi(2, 1, 3)
[(1, 2), (1, 3), (2, 3)]
>>> hanoi(3, 1, 3)
[(1, 3), (1, 2), (3, 2), (1, 3), (2, 1), (2, 3), (1, 3)]
>>> [len(hanoi(n, 1, 3)) for n in range(1, 11)]
[1, 3, 7, 15, 31, 63, 127, 255, 511, 1023]
```

The numbers of the three pegs add up to 6, so `6 - start - end` is the
number of the third peg.

Look at the base case: it returns `[]`, not `[[]]`. That is right, and the
reason is worth a moment. `stair_ways` returns a list of *ways*, and each
way is a list. `hanoi` returns *one* way, a list of moves, and for 0 disks
this one way has no moves. Before you write a base case, say in words what
the function returns.

<!-- figure: trace
view: tree
function: hanoi
run: print(hanoi(2, 1, 3))
run: print(hanoi(3, 1, 3))
-->

A tower of `n` disks needs 2ⁿ - 1 moves: one move for the largest disk, and
twice the moves of a tower of `n` - 1 disks. A legend tells of monks who
move a tower of 64 golden disks, one disk a second, and says that the
world ends when they finish. That takes 2⁶⁴ - 1 seconds, about 585 billion
years. Exponential growth protects the world.

The recursive solution has three lines of thought, and it never mentions
the single disks. That is the strength of the method of this lecture:
describe the first decision, trust the recursive calls, and the details
take care of themselves.

#### Try it now [Extension] — count the moves, find the largest disk (6 minutes)

Do not run `hanoi` for the first question.

1. Write `hanoi_moves(n)`, which returns the number of moves of
   `hanoi(n, 1, 3)` with a tree recursion of its own: no list is built.
2. In the list of moves for 3 disks, the largest disk moves once. At which
   position of the list is that move? At which position is it for `n`
   disks?

<details>
<summary>Reveal solution</summary>

```python
def hanoi_moves(n):
    """Return the number of moves that take a tower of n disks to another peg.

    >>> hanoi_moves(3)
    7
    >>> hanoi_moves(10)
    1023
    >>> hanoi_moves(64)
    18446744073709551615
    """
    if n == 0:
        return 0
    smaller = hanoi_moves(n - 1)
    return smaller + 1 + smaller
```

```python
>>> hanoi_moves(10) == len(hanoi(10, 1, 3))
True
>>> hanoi(3, 1, 3)[3]
(1, 3)
```

The function follows `hanoi` line by line, with numbers in the place of
lists. The value of the recursive call is needed twice, so it is computed
once and named: `hanoi_moves(64)` makes 65 calls. The move of the largest
disk stands in the middle of the list, at position 2ⁿ⁻¹ - 1, because
2ⁿ⁻¹ - 1 moves of the smaller disks come before it. For 3 disks that is
position 3.

</details>

---

## Hour 3 — Trees as data

So far the tree was the shape of a *process*: a picture of calls that exists
only while the program runs. This hour turns to *data* with the same shape.
Recursive functions fit such data well, because the calls of the function
follow the branches of the data.

### 9. Lists inside lists

An item of a linked list can be any value. So it can be a linked list.

```python
from sicp import pair, first, rest, nil, is_nil, is_pair, llist, show
```

```python
>>> x = llist(llist(1, 2), 3, 4)
>>> x
pair(pair(1, pair(2, nil)), pair(3, pair(4, nil)))
>>> show(x)
'((1 2) 3 4)'
>>> first(x)
pair(1, pair(2, nil))
>>> first(rest(x))
3
```

The list `x` has three items. Its first item is a list of two items.

```text
  x
  │
  ▼
┌───┬───┐    ┌───┬───┐    ┌───┬─────┐
│ ● │ ●─┼───►│ 3 │ ●─┼───►│ 4 │ nil │
└─┼─┴───┘    └───┴───┘    └───┴─────┘
  │
  ▼
┌───┬───┐    ┌───┬─────┐
│ 1 │ ●─┼───►│ 2 │ nil │
└───┴───┘    └───┴─────┘
```

A list whose items may be lists is a **nested list**. Another way to look
at it is as a tree: the items of the list are the branches, and an item
that is a list is a smaller tree.

```text
        x
      / | \
     ●  3  4
    / \
   1   2
```

The values at the ends of the branches, which are not lists themselves, are
called **atoms** in Lisp: they are not made of parts. The nested list `x`
has three items and four atoms. `length` of Week 7 counts the items. To
count the atoms, a function must go into the items as well.

```python
def length(s):
    """Return the number of items of the linked list s."""
    if is_nil(s):
        return 0
    return 1 + length(rest(s))

def count_atoms(x):
    """Return the number of atoms of the nested list x."""
    if is_nil(x):
        return 0
    if not is_pair(x):
        return 1
    in_first = count_atoms(first(x))
    in_rest = count_atoms(rest(x))
    return in_first + in_rest
```

```python
>>> length(x)
3
>>> count_atoms(x)
4
>>> both = llist(x, x)
>>> show(both)
'(((1 2) 3 4) ((1 2) 3 4))'
>>> length(both)
2
>>> count_atoms(both)
8
```

`count_atoms` has three cases, and they are worth learning by heart.

- The empty list has no atoms.
- A value that is not a pair is an atom itself: 1.
- A pair has the atoms of its first part and the atoms of its rest.

A function on a list of Week 7 called itself on the rest only. This one
calls itself on the first part *and* on the rest, because both may be
lists. The data has two parts, so the function makes two calls: a tree
recursion whose tree is the data itself.

<!-- figure: trace
setup: from sicp import first, rest, llist
setup: from sicp import is_nil, is_pair
function: count_atoms
program:
    x = llist(llist(1, 2), 3, 4)
run: print(count_atoms(x))
-->

In the figure the Pairs picture shows `x` with its second row, and the
frames show how deep the recursion is at each moment.

The same three cases build a new nested list. `scale_nested` multiplies
every atom by a factor and keeps the shape:

```python
def scale_nested(x, factor):
    """Return a nested list like x in which every atom is multiplied by factor."""
    if is_nil(x):
        return nil
    if not is_pair(x):
        return x * factor
    return pair(scale_nested(first(x), factor), scale_nested(rest(x), factor))
```

```python
>>> show(scale_nested(x, 10))
'((10 20) 30 40)'
>>> show(scale_nested(llist(1, llist(2, llist(3, 4), 5)), 2))
'(2 (4 (6 8) 10))'
```

> **Lisp connection.** SICP section 2.2.2 calls the atoms the *leaves* of
> the tree, and its procedure has the same three cases:
>
> ```scheme
> (define (count-leaves x)
>   (cond ((null? x) 0)
>         ((not (pair? x)) 1)
>         (else (+ (count-leaves (car x))
>                  (count-leaves (cdr x))))))
> ```
>
> Lisp programs are written in this very notation: `(+ (* 2 3) 4)` is a
> nested list of three items, and its first item after the `+` is a list
> again. A Lisp program is a tree that the language can take apart with
> `car` and `cdr`. Weeks 9, 14, and 15 build on this fact.

#### Try it now [Core live] — all atoms in one flat list (8 minutes)

Write `flatten(x)`. It returns a linked list of all atoms of the nested
list `x`, from left to right, with no nesting left:
`flatten` of `((1 2) 3 4)` is `(1 2 3 4)`. Use the three cases. `append` of
Week 7 is given.

```python
def append(s, t):
    """Return a linked list of the items of s followed by the items of t."""
    if is_nil(s):
        return t
    return pair(first(s), append(rest(s), t))
```

<details>
<summary>Reveal solution</summary>

```python
def flatten(x):
    """Return a linked list of the atoms of the nested list x, in order.

    >>> show(flatten(llist(llist(1, 2), 3, 4)))
    '(1 2 3 4)'
    >>> show(flatten(llist(1, llist(2, llist(3, 4)), 5)))
    '(1 2 3 4 5)'
    >>> show(flatten(nil))
    '()'
    """
    if is_nil(x):
        return nil
    if not is_pair(x):
        return llist(x)
    return append(flatten(first(x)), flatten(rest(x)))
```

An atom becomes a list of one item, so that every call returns a list and
`append` can join the two results. SICP asks for this procedure in
Exercise 2.28 and calls it `fringe`.

</details>

### 10. Trees with labels

A nested list keeps its values at the ends of the branches. Many trees have
a value at *every* point: a family tree has a person at every point, and
the tree of calls of `fib` has a call at every point. The module `sicp`
has a data type for such trees.

```python
from sicp import tree, label, branches, is_leaf
```

```python
>>> t = tree(3, [tree(1), tree(2, [tree(1), tree(1)])])
>>> label(t)
3
>>> branches(t)
[tree(1), tree(2, [tree(1), tree(1)])]
>>> label(branches(t)[1])
2
>>> is_leaf(t)
False
>>> is_leaf(branches(t)[0])
True
```

```text
        3
       / \
      1   2
         / \
        1   1
```

> **What a tree is**
>
> A tree has a **label** and a list of **branches**. Each branch is a tree.

The definition uses the term that it defines, as the definition of a linked
list does. It has no separate case for an empty tree. It ends at a tree
whose list of branches is empty: a **leaf**. The functions are a
constructor and selectors in the sense of Week 6:

| Function | What it does |
|---|---|
| `tree(label, branches)` | makes a tree; `branches` is a list of trees |
| `tree(label)` | makes a leaf |
| `label(t)` | the label of `t` |
| `branches(t)` | the list of the branches of `t` |
| `is_leaf(t)` | `True` if `t` has no branches |

The branches come as a Python list, so everything of Week 7 works on them:
`len(branches(t))`, an index, a `for` statement, a comprehension. A label
can be any value. A tree is displayed as the call that makes it, as a pair
is.

Some more words are useful. The label at the top is the **root** label.
Every tree inside a tree is a **subtree**, and the place where a subtree
starts is a **node**. The tree `t` above has five nodes, and three of them
are leaves. The **height** of a tree is the number of steps from the root
down to the lowest leaf: `t` has height 2, and a leaf has height 0.

Trees are built from the leaves upwards, because a tree needs its branches
when it is made:

```python
>>> low = tree(2, [tree(1), tree(1)])
>>> t == tree(3, [tree(1), low])
True
>>> staff = tree("Ada", [tree("Ben", [tree("Dan"), tree("Eve")]),
...                      tree("Cy", [tree("Fay")])])
>>> label(staff)
'Ada'
>>> [label(b) for b in branches(staff)]
['Ben', 'Cy']
```

> **Supporting.** How does the module store a tree? Programs above the
> barrier cannot tell and need not know (Week 6). One representation that
> would serve is a Python list with the label in front of the branches:
>
> ```python
> def tree_as_list(label, branches):
>     return [label] + branches
>
> def label_of_list(t):
>     return t[0]
>
> def branches_of_list(t):
>     return t[1:]
> ```
>
> The module uses another one, which displays a tree in a readable form and
> gives a clear message when a function gets a value that is not a tree.

### 11. Recursion on trees

How many leaves does a tree have? Follow the definition. A leaf has one
leaf, itself. Any other tree has the leaves of its branches, all together.

```python
def count_leaves(t):
    """Return the number of leaves of the tree t."""
    if is_leaf(t):
        return 1
    return sum([count_leaves(b) for b in branches(t)])
```

```python
>>> count_leaves(t)
3
>>> count_leaves(staff)
3
>>> count_leaves(tree(7))
1
```

The comprehension makes one recursive call for every branch and collects
the answers in a list, and `sum` combines them. A tree may have two
branches or ten, so the function may call itself two times or ten times:
again a tree recursion that follows the shape of the data.

<!-- figure: trace
setup: from sicp import tree, branches, is_leaf
function: count_leaves
program:
    low = tree(2, [tree(1), tree(1)])
    t = tree(3, [tree(1), low])
run: print(count_leaves(t))
-->

The figure draws the tree, and a thick border marks the subtree that the
current call works on. Watch the border walk through the tree: down to a
leaf, back up, and down the next branch.

Three more functions show the pattern and its variations.

```python
def count_nodes(t):
    """Return the number of nodes of the tree t."""
    return 1 + sum([count_nodes(b) for b in branches(t)])

def height(t):
    """Return the height of the tree t: the number of steps from the root
    down to the lowest leaf."""
    if is_leaf(t):
        return 0
    return 1 + max([height(b) for b in branches(t)])

def leaves(t):
    """Return the list of the labels of the leaves of t, from left to right."""
    if is_leaf(t):
        return [label(t)]
    return [x for b in branches(t) for x in leaves(b)]
```

```python
>>> count_nodes(t)
5
>>> height(t)
2
>>> leaves(t)
[1, 1, 1]
>>> count_nodes(staff), height(staff), leaves(staff)
(6, 2, ['Dan', 'Eve', 'Fay'])
```

`count_nodes` has no `if` at all. Where is its base case? A leaf has no
branches, so the comprehension makes no call and gives `[]`, and `sum([])`
is 0. The recursion ends where the data ends. `height` cannot do the same,
because `max([])` is an error: the largest of no numbers does not exist. So
it treats a leaf separately. In `leaves` the comprehension with two `for`
clauses joins the lists that the branches return, as it did for the
permutations.

> **How to write a function on a tree**
>
> 1. Assume that the function is already right for every branch. Then
>    `[f(b) for b in branches(t)]` is the list of the answers for the
>    branches.
> 2. Combine the label of `t` with these answers: with `sum`, with `max`,
>    with `+`, or by making a new tree.
> 3. Ask what happens at a leaf, where the list of answers is empty. If the
>    combination is still right, you are done. If not, add a case for
>    leaves.

A function can also *return* a tree. This one applies a function to every
label and keeps the shape. It is the `map` of trees:

```python
def tree_map(f, t):
    """Return a tree like t in which f has been applied to every label."""
    return tree(f(label(t)), [tree_map(f, b) for b in branches(t)])
```

```python
>>> tree_map(lambda x: x * x, t)
tree(9, [tree(1), tree(4, [tree(1), tree(1)])])
>>> tree_map(len, staff)
tree(3, [tree(3, [tree(3), tree(3)]), tree(2, [tree(3)])])
>>> t
tree(3, [tree(1), tree(2, [tree(1), tree(1)])])
```

The last line shows that `t` is unchanged: `tree_map` builds a new tree.
The display of a large tree is hard to read on one line. A recursive
function that prints (Week 4) shows the shape, with every label further to
the right than the label above it:

```python
def print_tree(t, indent=0):
    """Print the labels of t, one on a line, each branch below its tree
    and two spaces further to the right."""
    print("  " * indent + str(label(t)))
    for b in branches(t):
        print_tree(b, indent + 1)
```

```python
>>> print_tree(staff)
Ada
  Ben
    Dan
    Eve
  Cy
    Fay
```

`print_tree` is called for its effect, so it uses a `for` statement and
not a comprehension. Its second parameter has a default value (Week 5):
the first call leaves it out, and the recursive calls pass it.

#### Try it now [Core live] — two functions on trees (8 minutes)

Use the three steps.

- `total(t)` returns the sum of all labels of a tree of numbers.
- `contains(t, x)` returns `True` if some label of the tree `t` equals `x`,
  otherwise `False`.

<details>
<summary>Reveal solution</summary>

```python
def total(t):
    """Return the sum of the labels of the tree t.

    >>> total(tree(3, [tree(1), tree(2, [tree(1), tree(1)])]))
    8
    >>> total(tree(7))
    7
    """
    return label(t) + sum([total(b) for b in branches(t)])

def contains(t, x):
    """Return True if a label of the tree t equals x, otherwise False.

    >>> contains(tree(3, [tree(1), tree(2, [tree(5), tree(1)])]), 5)
    True
    >>> contains(tree(3, [tree(1), tree(2, [tree(5), tree(1)])]), 4)
    False
    >>> contains(tree(7), 7)
    True
    """
    return label(t) == x or any([contains(b, x) for b in branches(t)])
```

Neither function needs a case for leaves: `sum([])` is 0, and `any([])` is
`False`, which are the right answers for "no branches".

</details>

#### Try it now [Extension] — every path to a leaf (8 minutes)

A **path** of a tree is the list of the labels on the way from the root
down to a leaf. Write `paths(t)`, which returns the list of all paths of
`t`, from left to right. This is a function of Hour 2 on the data of Hour
3: it returns a list of ways. Think first about what it returns for a leaf.

<details>
<summary>Reveal solution</summary>

```python
def paths(t):
    """Return the list of all paths from the root of t to a leaf.

    >>> paths(tree(3, [tree(1), tree(2, [tree(5), tree(1)])]))
    [[3, 1], [3, 2, 5], [3, 2, 1]]
    >>> paths(tree(7))
    [[7]]
    """
    if is_leaf(t):
        return [[label(t)]]
    return [[label(t)] + p for b in branches(t) for p in paths(b)]
```

A leaf has one path, which holds its own label: `[[label(t)]]`, a list of
one way. For any other tree, the root label goes in front of every path of
every branch. The comprehension has the shape of `permutations`: one `for`
clause for the cases, one for the results of the recursive call.

</details>

### 12. A process becomes data

Hour 1 drew the tree of calls of `fib` on paper. With the tree data type, a
program can build that tree as a value. Each node holds the value that the
call returns.

```python
def fib_tree(n):
    """Return the tree of the calls of fib(n). The label of a node is the
    value that its call returns."""
    if n < 2:
        return tree(n)
    left = fib_tree(n - 1)
    right = fib_tree(n - 2)
    return tree(label(left) + label(right), [left, right])
```

```python
>>> fib_tree(3)
tree(2, [tree(1, [tree(1), tree(0)]), tree(1)])
>>> print_tree(fib_tree(4))
3
  2
    1
      1
      0
    1
  1
    1
    0
```

<!-- figure: trace
setup: from sicp import tree, label
function: fib_tree
run: t = fib_tree(3)
run: t = fib_tree(4)
-->

Now the questions of Hour 1 are questions about a value, and the functions
of this hour answer them.

```python
>>> f5 = fib_tree(5)
>>> label(f5)
5
>>> count_nodes(f5) == fib_calls(5)
True
>>> height(f5)
4
>>> leaves(f5)
[1, 0, 1, 1, 0, 1, 0, 1]
>>> sum(leaves(f5))
5
```

The number of nodes is the number of calls: 15. The height is 4, so the
longest chain of waiting calls has 5 frames. The last two lines explain why
the process is so slow. Every leaf is a call of `fib(1)` or `fib(0)`, which
returns 1 or 0, and every other call only adds what its branches return.
So `fib(n)` is computed by adding up ones, one at a time: the tree has at
least `fib(n)` leaves. A process that counts to its result in steps of 1
needs as many steps as the result is large.

This turn is typical of the course. First something is a part of how
programs run. Then we find a way to make it a value: we name it, pass it to
functions, and compute with it. Functions took this step in Week 5. The
tree of a computation takes it here. In Weeks 14 and 15 the program itself
is a tree that another program walks through.

---

## Summary

- A function that calls itself more than once produces a
  **tree-recursive process**. Its calls form a **tree of calls**; the
  frames that exist at one time are the calls on one path of the tree.
- The recursive `fib` makes about 1.6ⁿ calls, because it computes the same
  values again and again. An iterative process computes the same numbers in
  `n` steps.
- To **count** possibilities, split them by a first decision into cases
  that do not overlap and leave nothing out, and add the results. A solved
  problem counts 1, and a problem that cannot be solved counts 0.
- `count_partitions` and `count_change` decide whether the largest part, or
  the first kind of coin, is used at least once or not at all.
- To **list** the possibilities, keep the recursion and change the values:
  1 becomes `[[]]`, 0 becomes `[]`, and each case puts its decision in
  front of every result of its recursive call.
- **Subsets** decide for each item: in or out. **Permutations** have one
  case for every item, and a comprehension with two `for` clauses joins the
  cases. The **Towers of Hanoi** are solved by trusting the solution for
  `n` - 1 disks twice.
- A **nested list** is a tree whose **atoms** are at the ends. A function
  on it has three cases: `nil`, an atom, and a pair, for which it calls
  itself on the first part and on the rest.
- A **tree** has a label and a list of branches, and each branch is a tree.
  A **leaf** has no branches. `tree`, `label`, `branches`, and `is_leaf` of
  the module `sicp` are its constructor and selectors.
- A function on a tree combines the label with the answers for the
  branches, `[f(b) for b in branches(t)]`. Often the empty list of a leaf
  ends the recursion without a case of its own.
- A tree of calls can itself be built as a tree of data and then be
  examined by functions.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
def hops(n):
    if n == 0:
        return 1
    if n < 0:
        return 0
    return hops(n - 1) + hops(n - 3)

print(hops(3), hops(4), hops(6))
```

**2.**

```python
def trail(n):
    if n < 2:
        return [n]
    return [n] + trail(n - 1) + trail(n - 2)

print(trail(3))
print(len(trail(5)))
```

**3.**

```python
def pay(amount, coins):
    if amount == 0:
        return 1
    if amount < 0 or len(coins) == 0:
        return 0
    return pay(amount - coins[0], coins) + pay(amount, coins[1:])

print(pay(6, (4, 2)), pay(6, (2, 4)), pay(5, (4, 2)), pay(0, ()))
```

**4.**

```python
def words(n):
    if n == 0:
        return [[]]
    return [[c] + more for c in "ab" for more in words(n - 1)]

print(words(1))
print(len(words(3)), words(2)[1])
```

**5.**

```python
def moves(n, start, end):
    if n == 0:
        return []
    spare = 6 - start - end
    return moves(n - 1, start, spare) + [(start, end)] + moves(n - 1, spare, end)

print(moves(2, 3, 1))
print(len(moves(5, 1, 2)), moves(4, 1, 3)[7])
```

**6.**

```python
from sicp import llist, first, rest, is_pair

def depth(x):
    if not is_pair(x):
        return 0
    return max(1 + depth(first(x)), depth(rest(x)))

print(depth(llist(1, 2)), depth(llist(1, llist(2, llist(3)))), depth(5))
```

**7.**

```python
from sicp import tree, label, branches, is_leaf

def widest(t):
    return max([len(branches(t))] + [widest(b) for b in branches(t)])

oak = tree(1, [tree(2, [tree(4), tree(5), tree(6)]), tree(3)])
print(widest(oak), label(branches(branches(oak)[0])[2]), is_leaf(branches(oak)[1]))
```

**8.**

```python
from sicp import tree, label, branches

def grow(n):
    if n == 0:
        return tree(0)
    return tree(n, [grow(n - 1), grow(n - 1)])

def count(t):
    return 1 + sum([count(b) for b in branches(t)])

print(grow(1))
print(count(grow(3)), label(branches(grow(3))[0]))
```

<details>
<summary>Reveal answers</summary>

The last line of each item displays the following. Items 2, 4, 5, and 8
have two lines.

```python
>>> print(hops(3), hops(4), hops(6))
2 3 6
>>> print(trail(3))
[3, 2, 1, 0, 1]
>>> print(len(trail(5)))
15
>>> print(pay(6, (4, 2)), pay(6, (2, 4)), pay(5, (4, 2)), pay(0, ()))
2 2 0 1
>>> print(words(1))
[['a'], ['b']]
>>> print(len(words(3)), words(2)[1])
8 ['a', 'b']
>>> print(moves(2, 3, 1))
[(3, 2), (3, 1), (2, 1)]
>>> print(len(moves(5, 1, 2)), moves(4, 1, 3)[7])
31 (1, 3)
>>> print(depth(llist(1, 2)), depth(llist(1, llist(2, llist(3)))), depth(5))
1 3 0
>>> print(widest(oak), label(branches(branches(oak)[0])[2]), is_leaf(branches(oak)[1]))
3 6 True
>>> print(grow(1))
tree(1, [tree(0), tree(0)])
>>> print(count(grow(3)), label(branches(grow(3))[0]))
15 2
```

- Item 1: a hop is 1 or 3 steps long. Three steps can be climbed as
  1 + 1 + 1 or as one hop of 3. `hops(6)` is `hops(5) + hops(3)`, which is
  4 + 2.
- Item 2: `trail` lists the arguments of the calls of the recursive `fib`
  in the order in which the calls are made: down the left side first. Its
  length is the number of calls, and `fib(5)` makes 15.
- Item 3: 6 is 4 + 2 or 2 + 2 + 2, whatever the order of the tuple is. The
  amount 5 cannot be paid with coins of 4 and 2. The amount 0 can be paid
  in one way, with no coins, even when no kind of coin is left: the test
  for 0 comes first.
- Item 4: the base case is `[[]]`, one word with no letters, so `words(1)`
  has one word for each letter. Every further letter doubles the number of
  words. With `[]` as the base case, every result would be empty.
- Item 5: the spare peg of 3 and 1 is 2. A tower of 5 disks needs 2⁵ - 1
  moves. The largest of 4 disks moves in the middle of the 15 moves, at
  position 7, straight from the start peg to the end peg.
- Item 6: `depth` counts how deeply the lists are nested. Going into the
  first part adds 1, and going along the rest adds nothing. An atom, and
  also `nil`, has depth 0.
- Item 7: `widest` returns the largest number of branches of any node. The
  root has 2 branches and its first branch has 3. `branches(oak)[0]` is the
  tree with the label 2, and its branch at position 2 has the label 6.
- Item 8: `grow(n)` has two equal branches at every node, so `grow(3)` has
  1 + 2 + 4 + 8 nodes. `count` needs no case for leaves, because `sum([])`
  is 0.

</details>

---

## Looking ahead

Exam 6 takes place next week. It covers this week.

The labels and atoms of this week were numbers and names of people. Next
week they are the parts of a formula: the expression `x * x + 3` is a tree
with operators at its nodes and numbers and **symbols** at its leaves. A
program can then compute with formulas as it computes with numbers, and
find, for example, the derivative of a function. **Symbolic computation**
is the subject of Week 9.
