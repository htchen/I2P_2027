# Week 7 Lecture Notes — Sequence Processing

> Part III · Abstraction with Data · Reading: *SICP* 2.2.1 and 2.2.3;
> *Composing Programs* 2.2 (every subsection except Dictionaries and Dot
> Notation); for linked lists, *Composing Programs*, second edition, 2.3.7

---

## Student route

- **Core:** build a linked list from pairs and write recursive functions on
  it; index and slice Python lists, tuples, and strings; walk through a
  sequence with `for`; build a new sequence with a list comprehension; see a
  computation as a pipeline of `map`, `filter`, and `reduce`.
- **Practice:** work through the [Week 7 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–14 are Intermediate, like Problem 3; and
  problems 15–16 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–16 when you can. Problems 17 to 19 do not
  ask for a function from a specification. In problem 17 you write the tests
  that tell a right function from wrong ones (Standard). In problem 18 you
  read new versions of a function and find those that do not do what the old
  one does (Standard). In problem 19 you read a program of sixty lines or
  more and add one function to it (Intermediate). The
  [examples](../examples/) are complete programs that you can run and
  change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions:
  [Sum of the Even Digits](../../week04/practice/README.md#p03-sum-of-the-even-digits)
  (Week 4, problem 3: a recursion on the digits of a number) and
  [General Summation](../../week05/practice/README.md#p06-general-summation)
  (Week 5, problem 6: a sum whose terms and indices are given by functions).
  On the website, **Start over** gives the empty starter back.
- **Supporting ideas:** the cost of slicing, `break` and `continue`, `zip`
  and `enumerate`, and the laziness of `map` and `filter` matter less this
  week than the two cases of a list and the three patterns.
- **Lisp connection:** boxes marked *Lisp connection* show the Scheme
  procedures of SICP section 2.2, from which this lecture is taken. They are
  not examined.

**Examinations.** There is no examination this week. Exam 5, in Week 8,
covers Week 6 and this week: data abstraction and sequence processing.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Build a linked list from pairs and `nil`, and draw it as boxes and
   pointers.
2. Write a function on a linked list by its two cases, the empty list and a
   pair, as a recursive process and as a loop.
3. Use Python lists, tuples, strings, and ranges through the operations that
   they share: length, indexing, slicing, membership, and iteration.
4. Trace and write `for` statements, and build a sequence without changing
   one.
5. Write a list comprehension with a map expression and a filter clause.
6. Describe a computation as a pipeline of enumerate, filter, map, and
   reduce, and write it with `map`, `filter`, and `reduce` or with a
   comprehension.
7. Choose between a linked list and a Python list by what each operation
   costs.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | How do two-part pairs hold a sequence of any length? | Write recursive functions on linked lists, then find the three patterns in them |
| 2 | What do Python's own sequences offer? | Index, slice, and loop over lists, tuples, and strings; write comprehensions |
| 3 | Why are sequences the plugs between the parts of a program? | Rewrite loops as pipelines of `map`, `filter`, and `reduce` |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Sequences from pairs

### 1. A sequence of any length

A pair holds two values. Most data does not come in twos: the digits of a
number, the scores of a class, the words of a sentence. Such data is a
**sequence**: it has a first item, a second item, and so on, and the number
of items is not known when the program is written.

Week 6 ended with a hint: the second selector of a pair is called `rest`.
Put one item in the first part of a pair, and put *the rest of the sequence*
in the rest. The rest of the sequence is a shorter sequence, so it is a pair
again.

```python
from sicp import pair, first, rest, nil, is_nil
```

```python
>>> s = pair(1, pair(2, pair(3, nil)))
>>> first(s)
1
>>> rest(s)
pair(2, pair(3, nil))
>>> first(rest(s))
2
>>> first(rest(rest(s)))
3
>>> rest(rest(rest(s)))
nil
```

The chain must end somewhere. `nil` is a value of the module `sicp`: the
**empty list**, the sequence that has no items. `is_nil` tells whether a
value is the empty list.

```python
>>> is_nil(rest(rest(rest(s))))
True
>>> is_nil(s)
False
```

A sequence that is built this way is a **linked list**. Its definition has
two cases:

> **What a linked list is**
>
> A linked list is either
>
> - the empty list `nil`, or
> - a pair whose first part is an item and whose rest is a linked list.

The definition uses the term that it defines, as a recursive function calls
itself. It is not circular, for the reason that a recursive function is not:
the second case refers to a *shorter* list, and the first case, `nil`, ends
the chain. Keep the two cases in mind. Every function of this hour is built
on them.

In a box-and-pointer diagram a linked list is a row of pairs. Each first
part holds an item, and each rest points to the next pair.

```text
  s
  │
  ▼
┌───┬───┐    ┌───┬───┐    ┌───┬─────┐
│ 1 │ ●─┼───►│ 2 │ ●─┼───►│ 3 │ nil │
└───┴───┘    └───┴───┘    └───┴─────┘
```

Writing one `pair` for every item is tiresome. The module has a shorthand:
`llist` takes any number of arguments and returns the linked list of them.

```python
>>> from sicp import llist
>>> llist(1, 2, 3)
pair(1, pair(2, pair(3, nil)))
>>> llist(1, 2, 3) == s
True
>>> llist()
nil
```

A linked list grows at its front: `pair(0, s)` is a list of four items, and
it takes one new pair. Step through the figure. The list is built from its
last item to its first, and the names `s`, `t`, and `u` end up on three
lists that share their pairs.

<!-- figure: trace
view: frames
program:
    from sicp import pair, first, rest, nil

    s = pair(3, nil)
    s = pair(2, s)
    s = pair(1, s)
    t = rest(s)
    u = pair(0, t)
-->

`t` is the list of 2 and 3, and `u` is the list of 0, 2, and 3. No pair was
copied for either of them. Sharing is safe here because none of our
functions changes a pair after it is made: nothing that is done with `u`
can alter `s`.

> **Lisp connection.** In Scheme the same list is written with `cons`, or
> with the procedure `list`, which is our `llist`:
>
> ```scheme
> (cons 1 (cons 2 (cons 3 nil)))
>
> (list 1 2 3)
> ```
>
> Scheme prints the result as `(1 2 3)`. The word *nil* is a contraction of
> the Latin *nihil*, nothing. Lists are so central to the language that it
> is named after them: Lisp stands for *list processing*. The function
> `show` of our module returns a value in this notation, as a string:
>
> ```python
> >>> from sicp import show
> >>> show(s)
> '(1 2 3)'
> ```

### 2. Recursion on a list

How many items does a linked list have? The definition of a list has two
cases, so the answer has two cases. The empty list has 0 items. Any other
list has one item more than its rest.

```python
def length(s):
    """Return the number of items of the linked list s."""
    if is_nil(s):
        return 0
    return 1 + length(rest(s))
```

```python
>>> length(s)
3
>>> length(nil)
0
```

This is the recursion of Week 4, with a list in the place of a number.
There, the base case was 0 or a number with one digit, and the recursive
call got a smaller number. Here the base case is `nil`, and the recursive
call gets the rest, a shorter list. Take the leap of faith in the same way:
assume that `length(rest(s))` is right, and check that adding 1 makes
`length(s)` right.

<!-- figure: eval
setup: from sicp import pair, first, rest, nil, is_nil, llist
function: length
expand: yes
expr: length(llist(1, 2, 3))
expr: length(nil)
-->

The same two cases give the sum of a list of numbers, and with a small
change the item at a given position.

```python
def total(s):
    """Return the sum of the numbers of the linked list s."""
    if is_nil(s):
        return 0
    return first(s) + total(rest(s))

def item(s, k):
    """Return the item at position k of the linked list s.

    The first item has position 0.
    """
    if k == 0:
        return first(s)
    return item(rest(s), k - 1)
```

```python
>>> total(s)
6
>>> item(s, 0)
1
>>> item(s, 2)
3
```

Positions start at 0, because the position of an item is the number of
`rest` steps that lead to it: `item(s, 2)` is `first(rest(rest(s)))`. In
`item` the recursion counts `k` down while it walks down the list. If the
list is too short, the walk arrives at `nil`, and `first` complains:

```python
>>> item(s, 5)
Traceback (most recent call last):
  ...
TypeError: first needs a pair, but its argument is nil
```

`length` and `total` are recursive processes in the sense of Week 4: every
call waits for the next one, so a list of `n` items needs `n` frames. A loop
walks down the same list in one frame.

```python
def length_iter(s):
    """Return the number of items of the linked list s, with a loop."""
    count = 0
    while not is_nil(s):
        count = count + 1
        s = rest(s)
    return count

def integers(a, b):
    """Return the linked list of the integers from a to b, both included."""
    result = nil
    while b >= a:
        result = pair(b, result)
        b = b - 1
    return result
```

```python
>>> integers(3, 7)
pair(3, pair(4, pair(5, pair(6, pair(7, nil)))))
>>> length(integers(1, 200))
200
>>> length_iter(integers(1, 100000))
100000
```

`integers` builds its list from the back, as the figure of section 1 did:
it starts with `nil` and puts `b`, then `b - 1`, and so on, in front. On the
list of 100000 integers the recursive `length` would stop with a
`RecursionError`: Python keeps about a thousand frames, as Week 4 showed.
Use recursion to think about a list, and use a loop when the list may be
long.

#### Try it now [Core live] — two functions with two cases (7 minutes)

Write two recursive functions.

- `last(s)` returns the last item of the linked list `s`, which is not
  empty.
- `count(s, x)` returns the number of items of `s` that are equal to `x`.

For each one, decide first what the base case is. It need not be `nil`.

<details>
<summary>Reveal solution</summary>

```python
def last(s):
    """Return the last item of the linked list s, which is not empty.

    >>> last(llist(3, 1, 4))
    4
    >>> last(llist(7))
    7
    """
    if is_nil(rest(s)):
        return first(s)
    return last(rest(s))

def count(s, x):
    """Return the number of items of the linked list s that are equal to x.

    >>> count(llist(1, 2, 1, 1), 1)
    3
    >>> count(llist(1, 2, 1, 1), 5)
    0
    >>> count(nil, 1)
    0
    """
    if is_nil(s):
        return 0
    if first(s) == x:
        return 1 + count(rest(s), x)
    return count(rest(s), x)
```

The base case of `last` is a list of one item: the pair whose rest is `nil`.
An empty list has no last item, so `nil` cannot be the base case. `count`
has the two cases of `length`, and its second case splits again: the first
item is counted, or it is not.

</details>

### 3. Functions that build lists

A function on a list can also return a list. Here is one that multiplies
every number of a list by `k`.

```python
def scale(s, k):
    """Return the linked list of the numbers of s, each multiplied by k."""
    if is_nil(s):
        return nil
    return pair(first(s) * k, scale(rest(s), k))
```

```python
>>> scale(s, 10)
pair(10, pair(20, pair(30, nil)))
>>> s
pair(1, pair(2, pair(3, nil)))
```

The function has the two cases again, and its result has them too: the
empty list for the empty list, and for a pair a new pair. `scale` does not
change `s`. It builds a new list, and `s` is what it was.

To join two lists, walk down the first one and put its items in front of the
second:

```python
def append(s, t):
    """Return the linked list of the items of s, followed by the items of t."""
    if is_nil(s):
        return t
    return pair(first(s), append(rest(s), t))
```

```python
>>> append(llist(1, 2), llist(3, 4))
pair(1, pair(2, pair(3, pair(4, nil))))
>>> append(nil, llist(3, 4))
pair(3, pair(4, nil))
```

The recursion is on `s` alone. `t` is never taken apart: the result ends in
the pairs of `t` itself, so `append` makes as many new pairs as `s` has
items, however long `t` is.

Reversing a list looks harder, because a linked list can be entered only at
its front. But a list is *built* from the back. So a loop that walks down
`s` and puts each item in front of a result produces the items in the
opposite order, with no extra effort.

```python
def reverse(s):
    """Return the linked list of the items of s in the opposite order."""
    result = nil
    while not is_nil(s):
        result = pair(first(s), result)
        s = rest(s)
    return result
```

```python
>>> reverse(llist(1, 2, 3, 4))
pair(4, pair(3, pair(2, pair(1, nil))))
```

The figure shows the state of the loop after every pass. Watch the pairs:
`s` moves to the right along the old list while `result` grows to the left.

<!-- figure: trace
view: table
setup: from sicp import pair, first, rest
setup: from sicp import nil, is_nil, llist
function: reverse
run: print(reverse(llist(1, 2, 3)))
-->

An item of a list may be any value, also a list. So there are lists of
lists, and `show` displays them as Lisp would:

```python
>>> table = llist(llist(1, 2), llist(3, 4), llist(5, 6))
>>> length(table)
3
>>> first(rest(table))
pair(3, pair(4, nil))
>>> show(table)
'((1 2) (3 4) (5 6))'
```

SICP calls this the **closure property** of pairs: the things that `pair`
makes can themselves be put together with `pair`. (This use of the word has
nothing to do with the closures of Week 5.) The property is what turns a
humble two-part glue into a tool for sequences now, and for trees next week.

#### Try it now [Core live] — two functions that build (7 minutes)

Write two recursive functions that return linked lists.

- `squares(s)` returns the list of the squares of the numbers of `s`.
- `evens(s)` returns the list of the even numbers of `s`, in their order.

<details>
<summary>Reveal solution</summary>

```python
def squares(s):
    """Return the linked list of the squares of the numbers of s.

    >>> squares(llist(1, 2, 3))
    pair(1, pair(4, pair(9, nil)))
    >>> squares(nil)
    nil
    """
    if is_nil(s):
        return nil
    return pair(first(s) * first(s), squares(rest(s)))

def evens(s):
    """Return the linked list of the even numbers of s.

    >>> evens(llist(1, 2, 3, 4, 6))
    pair(2, pair(4, pair(6, nil)))
    >>> evens(llist(1, 3))
    nil
    """
    if is_nil(s):
        return nil
    if first(s) % 2 == 0:
        return pair(first(s), evens(rest(s)))
    return evens(rest(s))
```

`squares` is `scale` with another expression in one place. `evens` is
`count` with another result: where `count` adds 1 or adds nothing, `evens`
makes a pair or makes none.

</details>

### 4. Three patterns

The functions of this hour repeat themselves. Week 5 taught what to do about
that: when several functions share a shape, write the shape once, as a
function that takes the changing part as an argument.

`scale` and `squares` apply a function to every item:

```python
def map_llist(f, s):
    """Return the linked list of f(x) for every item x of the linked list s."""
    if is_nil(s):
        return nil
    return pair(f(first(s)), map_llist(f, rest(s)))
```

`evens` keeps the items that pass a test:

```python
def filter_llist(keep, s):
    """Return the linked list of the items x of s for which keep(x) is true."""
    if is_nil(s):
        return nil
    if keep(first(s)):
        return pair(first(s), filter_llist(keep, rest(s)))
    return filter_llist(keep, rest(s))
```

`length`, `total`, and `count` walk down the list and combine every item
with a result so far. That is the loop of `length_iter`, with the combining
step as an argument:

```python
def reduce_llist(combine, s, start):
    """Combine start with the items of the linked list s, from left to right."""
    result = start
    while not is_nil(s):
        result = combine(result, first(s))
        s = rest(s)
    return result
```

```python
>>> from operator import add, mul
>>> numbers = integers(1, 5)
>>> map_llist(lambda x: x * x, numbers)
pair(1, pair(4, pair(9, pair(16, pair(25, nil)))))
>>> filter_llist(lambda x: x % 2 == 1, numbers)
pair(1, pair(3, pair(5, nil)))
>>> reduce_llist(add, numbers, 0)
15
>>> reduce_llist(mul, numbers, 1)
120
```

The three functions are called **map**, **filter**, and **reduce**. Each one
is a whole family of functions: `scale(s, 10)` is
`map_llist(lambda x: x * 10, s)`, and `length(s)` is
`reduce_llist(lambda result, x: result + 1, s, 0)`. Even `reverse` is a
reduction, with `pair` as the combining step:

```python
>>> reduce_llist(lambda result, x: pair(x, result), numbers, nil)
pair(5, pair(4, pair(3, pair(2, pair(1, nil)))))
```

And they fit together, because each takes a list and the first two return
one. Here is the sum of the squares of the odd numbers from 1 to 5:

```python
>>> odd = filter_llist(lambda x: x % 2 == 1, numbers)
>>> reduce_llist(add, map_llist(lambda x: x * x, odd), 0)
35
```

Hour 3 comes back to this way of writing programs. First we look at the
sequences that Python itself provides.

> **Lisp connection.** SICP defines the first pattern in section 2.2.1 and
> the third in section 2.2.3, where it is called `accumulate`:
>
> ```scheme
> (define (map proc items)
>   (if (null? items)
>       nil
>       (cons (proc (car items))
>             (map proc (cdr items)))))
>
> (define (accumulate op initial sequence)
>   (if (null? sequence)
>       initial
>       (op (car sequence)
>           (accumulate op initial (cdr sequence)))))
> ```
>
> `map` is our `map_llist`, line for line. `accumulate` combines from the
> right: the first item is combined with the result for the rest of the
> list. Our `reduce_llist` combines from the left, as the function `reduce`
> of Python does. For `add` and `mul` the direction does not matter. For
> other operations it does, and practice problem 12 is about the difference.

---

## Hour 2 — Python's sequences

### 5. Lists

Python has a sequence type of its own, the **list**. It is written with
square brackets.

```python
>>> digits = [3, 1, 4, 1, 5]
>>> len(digits)
5
>>> digits[0]
3
>>> digits[4]
5
>>> digits[-1]
5
```

`len` returns the number of items. An item is selected by its position in
square brackets, its **index**. Positions start at 0, as in `item` of Hour
1, so the last item of five has the index 4. A negative index counts from
the end: -1 is the last item, -2 the one before it. An index that does not
exist is an error:

```python
>>> digits[5]
Traceback (most recent call last):
  ...
IndexError: list index out of range
```

A **slice** selects a part of a list. `digits[a:b]` is the list of the items
from position `a` up to position `b`, without the item at `b` itself. A
missing bound means "from the start" or "to the end".

```text
index     0   1   2   3   4
        +---+---+---+---+---+
digits  | 3 | 1 | 4 | 1 | 5 |
        +---+---+---+---+---+
cut     0   1   2   3   4   5
```

An index names a box. The two numbers of a slice name cuts between the
boxes: `digits[1:3]` is what lies between cut 1 and cut 3, the two items
`[1, 4]`.

```python
>>> digits[1:3]
[1, 4]
>>> digits[2:]
[4, 1, 5]
>>> digits[:2]
[3, 1]
>>> digits[::2]
[3, 4, 5]
>>> digits[::-1]
[5, 1, 4, 1, 3]
```

The last two slices have a third number, the step: every second item, and,
with the step -1, the list backwards. Lists can also be joined, repeated,
searched, and compared:

```python
>>> [0] + digits
[0, 3, 1, 4, 1, 5]
>>> [1, 2] * 3
[1, 2, 1, 2, 1, 2]
>>> 4 in digits
True
>>> 7 in digits
False
>>> digits[:2] + digits[2:] == digits
True
>>> digits
[3, 1, 4, 1, 5]
```

Look at the last line. None of these operations changed `digits`: each one
made a new value. A Python list *can* be changed in place, and Week 10 shows
how, and why that power needs care. Until then we treat a list as we treat a
number or a pair: as a value that stays what it is.

An item of a list may be a list, as with linked lists:

```python
>>> rows = [[1, 2, 3], [4, 5, 6]]
>>> len(rows)
2
>>> rows[1]
[4, 5, 6]
>>> rows[1][0]
4
```

Everything that Hour 1 did with pairs has a counterpart here.

| Linked list | Python list |
|-------------|-------------|
| `nil` | `[]` |
| `pair(x, s)` | `[x] + s` |
| `first(s)` | `s[0]` |
| `rest(s)` | `s[1:]` |
| `is_nil(s)` | `s == []` |
| `length(s)` | `len(s)` |
| `item(s, k)` | `s[k]` |
| `append(s, t)` | `s + t` |
| `reverse(s)` | `s[::-1]` |

With the first five rows, a recursive function of Hour 1 can be translated
word for word:

```python
def total_list(s):
    """Return the sum of the numbers of the list s."""
    if s == []:
        return 0
    return s[0] + total_list(s[1:])
```

```python
>>> total_list(digits)
14
```

<!-- figure: eval
function: total_list
expand: yes
expr: total_list([3, 1, 4])
-->

The translation is correct, and it is wasteful. `rest(s)` hands over a pair
that already exists. `s[1:]` builds a new list of all the remaining items,
and it does so in every call: for a list of `n` items, that is
`n - 1` items, then `n - 2`, and so on, about `n * n / 2` copies in all. The
sum of a list has become a Θ(`n`²) process. A Python list is made to be
walked in another way.

### 6. The `for` statement

```python
def total_list(s):
    """Return the sum of the numbers of the list s."""
    result = 0
    for x in s:
        result = result + x
    return result
```

```python
>>> total_list(digits)
14
```

> **How a `for` statement is executed**
>
> 1. Evaluate the expression after `in`. Its value must be a sequence.
> 2. For each item of the sequence, in order: bind the name after `for` to
>    the item, then execute the body.

The name `x` is an ordinary name of the current frame. The loop binds it
again in every pass, and after the loop it is still bound to the last item.
The figure shows the state after every pass, and the item that the next pass
receives.

<!-- figure: trace
view: table
function: total_list
run: print(total_list([3, 1, 4]))
-->

Compare this with a `while` loop that does the same work:

```python
def total_while(s):
    """Return the sum of the numbers of the list s, with a while loop."""
    result, i = 0, 0
    while i < len(s):
        result, i = result + s[i], i + 1
    return result
```

The `while` loop needs a counter, a comparison, and an index, and each of
the three is a place for a mistake. The `for` statement has none of them.
Use `for` to walk through a sequence. Keep `while` for a loop that cannot
know in advance how often it will run, such as Euclid's algorithm.

A loop often needs the integers themselves. `range` provides them:

```python
>>> list(range(5))
[0, 1, 2, 3, 4]
>>> list(range(2, 6))
[2, 3, 4, 5]
>>> list(range(1, 10, 3))
[1, 4, 7]
```

`range(a, b)` starts at `a` and stops before `b`, as a slice does, and
`range(b)` starts at 0. A range is a sequence, but it does not store its
integers: it computes each one when it is asked for, so `range(10 ** 12)`
costs nothing. `list` makes a list out of any sequence, which is how the
session above shows what the ranges hold.

```python
def factorial(n):
    """Return n!, the product of the integers from 1 to n."""
    result = 1
    for k in range(1, n + 1):
        result = result * k
    return result
```

```python
>>> factorial(5)
120
```

A `for` loop can also build a list. The result starts as the empty list, and
every pass makes a new list with one more item at the end:

```python
def squares_list(s):
    """Return the list of the squares of the numbers of the list s."""
    result = []
    for x in s:
        result = result + [x * x]
    return result
```

```python
>>> squares_list(digits)
[9, 1, 16, 1, 25]
```

When a loop needs positions and not only items, let it walk through the
positions, `range(len(s))`:

```python
def is_sorted(s):
    """Return True if no item of the list s is larger than the item after it."""
    for i in range(len(s) - 1):
        if s[i] > s[i + 1]:
            return False
    return True
```

```python
>>> is_sorted([1, 1, 3, 4, 5])
True
>>> is_sorted(digits)
False
```

The loop compares each item with its neighbour, so it stops one position
before the end: `range(len(s) - 1)`. A `return` inside the loop ends the
loop and the function at once, as it does in a `while` loop.

> **Supporting.** Two statements change the course of a loop, in `for` and
> in `while` alike. `break` leaves the loop at once. `continue` skips the
> rest of the body and goes on with the next pass.
>
> ```python
> def first_negative(s):
>     """Return the first negative number of the list s, or None."""
>     found = None
>     for x in s:
>         if x < 0:
>             found = x
>             break
>     return found
> ```
>
> ```python
> >>> first_negative([3, -1, 4, -1, 5])
> -1
> ```
>
> Inside a function, a `return` in the loop usually says the same thing
> more directly. Two built-in functions are useful in a `for` header.
> `enumerate(s)` gives each item together with its position, and
> `zip(s, t)` walks through two sequences side by side; section 7 explains
> the two names after `for`.
>
> ```python
> >>> for i, x in enumerate(["a", "b"]):
> ...     print(i, x)
> 0 a
> 1 b
> >>> for x, y in zip([1, 2, 3], [10, 20, 30]):
> ...     print(x + y)
> 11
> 22
> 33
> ```

#### Try it now [Core live] — two loops (8 minutes)

Write two functions with `for` loops.

- `largest(s)` returns the largest number of the list `s`, which is not
  empty. Do not use `max`.
- `positions(s, x)` returns the list of the positions at which `x` occurs
  in the list `s`, in increasing order.

<details>
<summary>Reveal solution</summary>

```python
def largest(s):
    """Return the largest number of the list s, which is not empty.

    >>> largest([3, 1, 4, 1, 5])
    5
    >>> largest([-2, -7])
    -2
    """
    result = s[0]
    for x in s[1:]:
        if x > result:
            result = x
    return result

def positions(s, x):
    """Return the list of the positions at which x occurs in the list s.

    >>> positions([3, 1, 4, 1, 5], 1)
    [1, 3]
    >>> positions([3, 1, 4, 1, 5], 9)
    []
    """
    result = []
    for i in range(len(s)):
        if s[i] == x:
            result = result + [i]
    return result
```

`largest` starts with the first item, not with 0: a list of negative
numbers has a negative largest item. `positions` needs the positions, so it
walks through `range(len(s))`.

</details>

### 7. Tuples, ranges, and strings

A **tuple** is a sequence that is written with commas, usually inside
parentheses.

```python
>>> point = (3, 4)
>>> len(point)
2
>>> point[0]
3
>>> x, y = point
>>> y
4
>>> point + (5, 6)
(3, 4, 5, 6)
```

You have used tuples since Week 3. The multiple assignment `a, b = b, a`
builds the tuple `(b, a)` and takes it apart again. The third line from the
end above does the same with `point`: this is **unpacking**. A function can
return several values in the same way:

```python
def smallest_and_largest(s):
    """Return the smallest and the largest number of the sequence s."""
    return min(s), max(s)
```

```python
>>> smallest_and_largest(digits)
(1, 5)
>>> low, high = smallest_and_largest(digits)
>>> high - low
4
```

When should a sequence be a tuple, and when a list? A tuple can never be
changed, and a list can, from Week 10 on. By custom, a tuple holds a fixed
number of parts that play different roles, such as the two coordinates of a
point or a name with a score. A list holds any number of items of the same
kind. A tuple of two is Python's own pair: the rational numbers of Week 6
could store `(n, d)` below their barrier, and nothing above it would change.

A `for` statement can unpack every item into several names:

```python
>>> scores = [("Ada", 90), ("Alan", 85), ("Grace", 95)]
>>> for name, score in scores:
...     print(name, score)
Ada 90
Alan 85
Grace 95
```

A **string** is a sequence too. Its items are its characters.

```python
>>> word = "python"
>>> len(word)
6
>>> word[0]
'p'
>>> word[-1]
'n'
>>> word[1:4]
'yth'
>>> word[::-1]
'nohtyp'
>>> word + "s"
'pythons'
>>> "th" in word
True
```

Python has no separate type for one character: `word[0]` is a string of
length 1. And `in` asks more of a string than of a list: it looks for a
whole piece of text, not for one item. In Weeks 1–6 a string was a value
without parts. Now it can be taken apart, and so can a number, once `str`
has turned it into a string:

```python
def digit_sum(n):
    """Return the sum of the digits of the integer n, for n >= 0."""
    result = 0
    for ch in str(n):
        result = result + int(ch)
    return result
```

```python
>>> str(2027)
'2027'
>>> int("2027") + 1
2028
>>> digit_sum(2027)
11
```

Week 3 computed the same sum with `%` and `//`. `str(n)` is another
representation of the number, as a sequence of characters, and for some
problems it is the more convenient one.

Strings come with many functions of their own. They are called with a dot:

```python
>>> "Hello".upper()
'HELLO'
>>> "Hello".lower()
'hello'
>>> "to be or not to be".split()
['to', 'be', 'or', 'not', 'to', 'be']
>>> "-".join(["2027", "09", "13"])
'2027-09-13'
>>> "banana".replace("an", "AN")
'bANANa'
>>> "7".isdigit()
True
>>> "x".isalpha()
True
```

A function that belongs to a value and is called with a dot is a
**method**. For now, read `text.upper()` as `upper(text)`: the value before
the dot is the first argument. Week 11 explains where methods come from. No
method of a string changes the string. Each one returns a new value.

`split` cuts a string into a list of words, and `join` glues a list of
strings together, with the string before the dot between them. The dot also
reaches into a module: after `import math`, the square root function is
`math.sqrt`. We keep writing `from math import sqrt`, which needs no dot.

To build a string from values, write an `f` before the opening quote and put
expressions in braces. Python replaces each one by its value.

```python
>>> name, score = "Ada", 90
>>> f"{name} has {score} points"
'Ada has 90 points'
>>> f"{name} has {score + 5} points"
'Ada has 95 points'
>>> f"one third is about {1 / 3:.3f}"
'one third is about 0.333'
```

This is an **f-string**. After a colon comes a format: `.3f` means three
digits after the point.

Lists, tuples, strings, and ranges are four types, but one abstraction.

| Operation | Meaning | Works on |
|-----------|---------|----------|
| `len(s)` | the number of items | all four |
| `s[k]` | the item at position `k` | all four |
| `s[a:b]` | the items from `a` up to `b` | all four |
| `x in s` | is `x` in `s`? | all four |
| `for x in s:` | each item in order | all four |
| `s + t` | the items of `s`, then those of `t` | lists, tuples, strings |
| `min(s)`, `max(s)`, `sorted(s)` | the smallest, the largest, a sorted list | all four |

This is the lesson of Week 6 again. A function that uses only these
operations does not depend on how its sequence is represented:

```python
def count_of(s, x):
    """Return the number of items of the sequence s that are equal to x."""
    result = 0
    for y in s:
        if y == x:
            result = result + 1
    return result
```

```python
>>> count_of([1, 2, 1], 1)
2
>>> count_of((1, 2, 1), 1)
2
>>> count_of("banana", "a")
3
>>> count_of(range(10), 3)
1
```

#### Try it now [Core live] — strings as sequences (7 minutes)

Write two functions.

- `is_palindrome(text)` returns `True` if the string `text` reads the same
  backwards, and `False` otherwise. One expression is enough.
- `initials(phrase)` returns the first letters of the words of the string
  `phrase`, as capital letters in one string.

<details>
<summary>Reveal solution</summary>

```python
def is_palindrome(text):
    """Return True if the string text reads the same backwards.

    >>> is_palindrome("level")
    True
    >>> is_palindrome("lever")
    False
    >>> is_palindrome("")
    True
    """
    return text == text[::-1]

def initials(phrase):
    """Return the first letters of the words of phrase, as capital letters.

    >>> initials("structure and interpretation")
    'SAI'
    >>> initials("list processing")
    'LP'
    """
    result = ""
    for word in phrase.split():
        result = result + word[0].upper()
    return result
```

`text[::-1]` is the string backwards, so the comparison is the whole
function. `initials` is the loop of `squares_list` with a string as the
result: it starts with the empty string and adds one character in every
pass.

</details>

### 8. List comprehensions

The loop of `squares_list` takes four lines to say "the squares of the
items". Python has a notation that says it in one.

```python
>>> [x * x for x in digits]
[9, 1, 16, 1, 25]
>>> [x for x in digits if x > 2]
[3, 4, 5]
>>> [x * x for x in digits if x > 2]
[9, 16, 25]
```

This is a **list comprehension**. Its general form is

```text
[<map expression> for <name> in <sequence expression> if <filter expression>]
```

and it is evaluated like this: for each item of the sequence, bind the name
to the item; if the filter expression is true, evaluate the map expression,
and collect its value in a new list. The `if` part may be left out. A
comprehension is an expression. It has a value, and it changes nothing.

The sequence may be of any kind, and the name may be several names:

```python
>>> [k * k for k in range(1, 6)]
[1, 4, 9, 16, 25]
>>> [ch.upper() for ch in "abc"]
['A', 'B', 'C']
>>> [name for name, score in scores if score >= 90]
['Ada', 'Grace']
```

A list is often only a step on the way to one number. The built-in
functions `sum`, `min`, `max`, and `len` reduce a sequence to a value, and
so do `any` and `all`, which tell whether some item, or every item, is true.

```python
>>> sum([k * k for k in range(1, 6)])
55
>>> max([len(word) for word in "to be or not to be".split()])
3
>>> any([x > 4 for x in digits])
True
>>> all([x > 1 for x in digits])
False
>>> sorted(digits)
[1, 1, 3, 4, 5]
```

A comprehension may have more than one `for`. The first one is the outer
loop:

```python
>>> [(i, j) for i in range(1, 4) for j in range(1, i)]
[(2, 1), (3, 1), (3, 2)]
```

For `i` = 1 the inner range is empty. For `i` = 2 it holds 1, and for
`i` = 3 it holds 1 and 2.

> **Supporting.** A comprehension is also the cheaper way to build a list.
> The loop of `squares_list` makes a new list in every pass,
> `result + [x * x]`, and each of these copies all the items so far: for `n`
> items that is Θ(`n`²) steps. The comprehension builds one list, in Θ(`n`)
> steps. With a few thousand items you will not notice the difference. Week
> 10 shows how a loop can add an item to a list without a copy.

#### Try it now [Core live] — three comprehensions (6 minutes)

Write each function with one comprehension.

- `lengths(words)` returns the list of the lengths of the strings of the
  list `words`.
- `divisors(n)` returns the list of the positive integers that divide the
  positive integer `n`, in increasing order.
- `is_perfect(n)` returns `True` if `n` equals the sum of its divisors that
  are smaller than `n`, as 6 = 1 + 2 + 3 does.

<details>
<summary>Reveal solution</summary>

```python
def lengths(words):
    """Return the list of the lengths of the strings of the list words.

    >>> lengths(["to", "be", "or", "not"])
    [2, 2, 2, 3]
    >>> lengths([])
    []
    """
    return [len(word) for word in words]

def divisors(n):
    """Return the list of the positive integers that divide n, for n >= 1.

    >>> divisors(12)
    [1, 2, 3, 4, 6, 12]
    >>> divisors(7)
    [1, 7]
    """
    return [d for d in range(1, n + 1) if n % d == 0]

def is_perfect(n):
    """Return True if n is the sum of its divisors that are smaller than n.

    >>> is_perfect(6)
    True
    >>> is_perfect(28)
    True
    >>> is_perfect(12)
    False
    """
    return sum([d for d in divisors(n) if d < n]) == n
```

`lengths` only maps, `divisors` only filters, and `is_perfect` filters and
then reduces with `sum`. Hour 3 gives these three steps their place.

</details>

---

## Hour 3 — Sequences as conventional interfaces

### 9. Two programs with one shape

Here are two functions in the style of Week 3. The first returns the sum of
the squares of the odd integers from 1 to `n`. The second returns the list
of the even numbers among the Fibonacci numbers F(0), ..., F(`n`).

```python
def sum_odd_squares(n):
    """Return the sum of the squares of the odd integers from 1 to n."""
    result, k = 0, 1
    while k <= n:
        if k % 2 == 1:
            result = result + k * k
        k = k + 1
    return result

def even_fibs(n):
    """Return the list of the even numbers among F(0), ..., F(n)."""
    result, k = [], 0
    a, b = 0, 1
    while k <= n:
        if a % 2 == 0:
            result = result + [a]
        a, b, k = b, a + b, k + 1
    return result
```

```python
>>> sum_odd_squares(5)
35
>>> even_fibs(10)
[0, 2, 8, 34]
```

The two loops look quite different. But describe in words what each one
does:

- `sum_odd_squares` **enumerates** the integers from 1 to `n`, **filters**
  them, keeping the odd ones, **maps** each one to its square, and
  **reduces** the squares to one number with `+`, starting from 0.
- `even_fibs` **enumerates** the integers from 0 to `n`, **maps** each one
  to its Fibonacci number, **filters** them, keeping the even ones, and
  **reduces** the results to a list.

SICP draws such a description as a signal that flows through a chain of
stages, as in a signal-processing circuit:

```text
 enumerate:         filter:          map:            reduce:
 integers 1..n ───► odd?       ───►  square    ───►  +, 0

 enumerate:         map:             filter:         reduce:
 integers 0..n ───► F          ───►  even?     ───►  into a list
```

The loops hide this shape. In `sum_odd_squares` the enumeration is spread
over three lines (`k = 1`, `k <= n`, and `k = k + 1`), the filter is an
`if`, and the map and the reduction share one assignment. No part of the
loop *is* the filter, so no part of it can be named, tested, or used again.

The stages can only become separate pieces of program if something flows
between them. That something is a sequence.

### 10. `map`, `filter`, and `reduce`

Hour 1 wrote the three patterns for linked lists. For Python's sequences
they take a few lines:

```python
def map_list(f, s):
    """Return the list of f(x) for every item x of the sequence s."""
    return [f(x) for x in s]

def filter_list(keep, s):
    """Return the list of the items x of the sequence s for which keep(x) is true."""
    return [x for x in s if keep(x)]

def reduce_list(combine, s, start):
    """Combine start with the items of the sequence s, from left to right."""
    result = start
    for x in s:
        result = combine(result, x)
    return result
```

Now each stage of the two diagrams is one function call, and the programs
are the diagrams:

```python
from operator import add

def square(x):
    """Return the square of x."""
    return x * x

def is_odd(x):
    """Return True if the integer x is odd."""
    return x % 2 == 1

def is_even(x):
    """Return True if the integer x is even."""
    return x % 2 == 0

def fib(k):
    """Return the Fibonacci number F(k)."""
    a, b = 0, 1
    for _ in range(k):
        a, b = b, a + b
    return a

def sum_odd_squares(n):
    """Return the sum of the squares of the odd integers from 1 to n."""
    return reduce_list(add, map_list(square, filter_list(is_odd, range(1, n + 1))), 0)

def even_fibs(n):
    """Return the list of the even numbers among F(0), ..., F(n)."""
    return filter_list(is_even, map_list(fib, range(n + 1)))
```

```python
>>> sum_odd_squares(5)
35
>>> even_fibs(10)
[0, 2, 8, 34]
```

Read such an expression from the inside out: the innermost call is the
first stage. In `fib` the loop needs no item, only the right number of
passes; the name `_` is the custom for a name that is not used. Step
through the figure and watch a list travel from stage to stage.

<!-- figure: eval
setup: from operator import add
function: map_list
function: filter_list
function: reduce_list
function: square
function: is_odd
expr: reduce_list(add, map_list(square, filter_list(is_odd, [1, 2, 3, 4, 5])), 0)
expr: map_list(square, filter_list(is_odd, [1, 2, 3, 4, 5]))
-->

SICP calls the sequence a **conventional interface**. The stages agree on
one thing only: what passes between them is a sequence. That agreement is
enough to combine them in any order, to test each one alone, and to use
each one again in the next program. It is an abstraction barrier of Week 6,
turned sideways: the barrier now stands between the steps of a computation.

Python has the three functions built in. `map` and `filter` are always
available, and `reduce` is imported from the module `functools`:

```python
>>> from functools import reduce
>>> list(map(square, [1, 2, 3]))
[1, 4, 9]
>>> list(filter(is_odd, range(1, 6)))
[1, 3, 5]
>>> reduce(add, [1, 9, 25], 0)
35
>>> reduce(add, map(square, filter(is_odd, range(1, 6))), 0)
35
```

One thing is different. The built-in `map` and `filter` do not return
lists:

```python
>>> map(square, [1, 2, 3])
<map object at 0x...>
```

They return a value that produces its items one at a time, when something
asks for them. `list` asks for all of them, and so do a `for` statement,
`sum`, and `reduce`. Such a value is *lazy*, and Weeks 12 and 13 are about
laziness. Until then, wrap the result in `list` when you want to see it or
to select an item.

You have already met a second way to write a pipeline. A comprehension is a
map and a filter in one expression:

```python
def sum_odd_squares(n):
    """Return the sum of the squares of the odd integers from 1 to n."""
    return sum([k * k for k in range(1, n + 1) if k % 2 == 1])

def even_fibs(n):
    """Return the list of the even numbers among F(0), ..., F(n)."""
    return [fib(k) for k in range(n + 1) if fib(k) % 2 == 0]
```

```python
>>> sum_odd_squares(5)
35
>>> even_fibs(10)
[0, 2, 8, 34]
```

Python programmers usually prefer the comprehension, with `sum`, `max`,
`min`, `any`, or `all` as the reduction. `map`, `filter`, and `reduce` give
the stages names, which helps to see the structure of a computation, and
they exist under these names in almost every programming language.

> **Supporting.** A pipeline does not always do the least possible work.
> The loop of section 9 computes each Fibonacci number from the one before
> it. `map_list(fib, range(n + 1))` starts from the beginning for every `k`,
> and the comprehension calls `fib(k)` twice for every even number. For
> small `n` that is a fair price for a program that can be read at a glance.
> When it is not, the stages can stay and their insides can change: that is
> what the interface is for.

#### Try it now [Core live] — a loop as a pipeline (8 minutes)

Here is a function in the style of Hour 2.

```python
def letters_loop(text):
    """Return the number of letters in the words of text with more than 3 letters."""
    result = 0
    for word in text.split():
        if len(word) > 3:
            result = result + len(word)
    return result
```

```python
>>> letters_loop("a list is a pair or it is nil")
8
```

Name the four stages of the loop: what is enumerated, what is filtered, what
is mapped, and what is reduced? Then write the function twice more.

- `letters_pipeline(text)` uses `map_list`, `filter_list`, and
  `reduce_list`.
- `letters_short(text)` uses one comprehension and `sum`.

<details>
<summary>Reveal solution</summary>

```python
def is_long(word):
    """Return True if the string word has more than 3 characters."""
    return len(word) > 3

def letters_pipeline(text):
    """Return the number of letters in the words of text with more than 3 letters.

    >>> letters_pipeline("a list is a pair or it is nil")
    8
    >>> letters_pipeline("to be or not to be")
    0
    """
    return reduce_list(add, map_list(len, filter_list(is_long, text.split())), 0)

def letters_short(text):
    """Return the number of letters in the words of text with more than 3 letters.

    >>> letters_short("a list is a pair or it is nil")
    8
    >>> letters_short("to be or not to be")
    0
    """
    return sum([len(word) for word in text.split() if len(word) > 3])
```

The loop enumerates the words of the text, filters the words with more than
three letters, maps each word to its length, and reduces the lengths with
`+`, starting from 0. In the pipeline every stage is one call, and the
built-in `len` is the function that is mapped. In the comprehension the
filter and the map stand side by side, and `sum` is the reduction.

</details>

### 11. Nested mappings

Some enumerations have two levels. Here is a problem from SICP: for a
positive integer `n`, find all pairs of integers `i` and `j` with
1 <= `j` < `i` <= `n` whose sum is a prime number.

A comprehension with two `for` clauses enumerates the pairs. The second
clause may use the name of the first:

```python
def is_prime(n):
    """Return True if the integer n is a prime number."""
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d = d + 1
    return True

def prime_sum_pairs(n):
    """Return the list of (i, j, i + j) for 1 <= j < i <= n with a prime sum."""
    return [(i, j, i + j)
            for i in range(1, n + 1)
            for j in range(1, i)
            if is_prime(i + j)]
```

```python
>>> prime_sum_pairs(5)
[(2, 1, 3), (3, 2, 5), (4, 1, 5), (4, 3, 7), (5, 2, 7)]
```

The comprehension is a short way to write two loops, one inside the other,
with the filter in the innermost body:

```python
def prime_sum_pairs_loop(n):
    """Return the list of (i, j, i + j) for 1 <= j < i <= n with a prime sum."""
    result = []
    for i in range(1, n + 1):
        for j in range(1, i):
            if is_prime(i + j):
                result = result + [(i, j, i + j)]
    return result
```

```python
>>> prime_sum_pairs_loop(5) == prime_sum_pairs(5)
True
```

The pipeline is the one of section 9 with a richer first stage: enumerate
the pairs, filter them by the sum, and map each pair to a tuple of three.

> **Lisp connection.** SICP writes the same pipeline with `map`, `filter`,
> and a procedure `flatmap`, which maps and then joins the resulting lists
> into one:
>
> ```scheme
> (define (prime-sum-pairs n)
>   (map make-pair-sum
>        (filter prime-sum?
>                (flatmap
>                 (lambda (i)
>                   (map (lambda (j) (list i j))
>                        (enumerate-interval 1 (- i 1))))
>                 (enumerate-interval 1 n)))))
> ```
>
> Read it from the bottom: enumerate `i`, for each `i` enumerate `j` and
> make the pair, filter, map. The two `for` clauses of the comprehension do
> the work of `flatmap`.

### 12. One interface, two representations

This lecture has shown two kinds of sequence, and each has its `map`, its
`filter`, and its `reduce`. Programs that are written with the three
patterns look the same for both:

```python
>>> reduce_llist(add, map_llist(square, filter_llist(is_odd, integers(1, 5))), 0)
35
>>> reduce_list(add, map_list(square, filter_list(is_odd, range(1, 6))), 0)
35
```

Below that interface the two representations are very different, and the
difference shows in what each operation costs. Here `n` is the number of
items.

| Operation | Linked list | Python list |
|-----------|-------------|-------------|
| the first item | `first(s)`: Θ(1) | `s[0]`: Θ(1) |
| the item at position `k` | `item(s, k)`: Θ(`k`) | `s[k]`: Θ(1) |
| the number of items | `length(s)`: Θ(`n`) | `len(s)`: Θ(1) |
| everything but the first item | `rest(s)`: Θ(1), shared | `s[1:]`: Θ(`n`), a copy |
| one more item at the front | `pair(x, s)`: Θ(1), shared | `[x] + s`: Θ(`n`), a copy |

A Python list keeps its items side by side in one block of memory, and it
keeps their number. So it finds any position at once, but it cannot share a
part of itself: every slice is a copy. A linked list is a chain. It is
entered at the front, grows at the front for the price of one pair, and
shares its tail with every list that was built from it, but the only way to
position `k` is `k` steps along the chain.

In everyday Python the list and the comprehension are the standard tools,
and you will use them from now on. The linked list has earned its place in
this course for other reasons. It shows that a sequence needs nothing but
pairs. Its two cases are recursion on data in its purest form. And it will
come back: as the branches of trees next week, as streams that are computed
only when needed in Week 13, and as the programs of the Lisp interpreter in
Weeks 14 and 15, where a program is itself a linked list.

The module `sicp` connects the two worlds. `to_list` returns the Python list
of the items of a linked list:

```python
>>> from sicp import to_list
>>> to_list(integers(1, 5))
[1, 2, 3, 4, 5]
>>> [x * x for x in to_list(integers(1, 5))]
[1, 4, 9, 16, 25]
```

#### Try it now [Core live] — from one representation to the other (7 minutes)

Write the two conversions yourself.

- `from_python(items)` returns the linked list of the items of the Python
  list `items`, in the same order. Remember from which end a linked list is
  built.
- `to_python(s)` returns the Python list of the items of the linked list
  `s`, as `to_list` does. Use a loop.

<details>
<summary>Reveal solution</summary>

```python
def from_python(items):
    """Return the linked list of the items of the Python list items.

    >>> from_python([1, 2, 3])
    pair(1, pair(2, pair(3, nil)))
    >>> from_python([])
    nil
    """
    result = nil
    for x in items[::-1]:
        result = pair(x, result)
    return result

def to_python(s):
    """Return the Python list of the items of the linked list s.

    >>> to_python(llist(1, 2, 3))
    [1, 2, 3]
    >>> to_python(nil)
    []
    """
    result = []
    while not is_nil(s):
        result = result + [first(s)]
        s = rest(s)
    return result
```

A linked list is built from its last item, so `from_python` walks through
the Python list backwards. A Python list grows at its end, so `to_python`
walks down the linked list from the front. Each representation has a
cheap end, and the two functions use it.

</details>

---

## Summary

- A **linked list** is the empty list `nil` or a pair of an item and a
  linked list. `llist` builds one from its items, and `is_nil` tells
  whether a list is empty.
- A function on a linked list follows the two cases of the definition: a
  base case for `nil`, and a recursive call on `rest(s)`. A loop that walks
  down the list does the same work in one frame.
- A linked list is built from the back and shares its pairs. `append` makes
  new pairs for its first argument only.
- A Python **list** is written with square brackets. `len(s)`, the index
  `s[k]`, the slice `s[a:b]`, `x in s`, and `s + t` work on lists,
  **tuples**, and **strings** alike; a **range** is a sequence of integers
  that is not stored. Until Week 10 a sequence is never changed: every
  operation makes a new value.
- A **`for` statement** binds a name to each item of a sequence in turn and
  executes its body. `range(len(s))` gives the positions.
- A **tuple** groups a fixed number of values. It is unpacked by an
  assignment with several names, also in the header of a `for` statement.
- A **method** is a function that is called with a dot, such as
  `text.split()`. An **f-string** puts the values of expressions into a
  string.
- A **list comprehension** `[<map> for <name> in <sequence> if <filter>]`
  builds a list by mapping and filtering.
- **Map**, **filter**, and **reduce** are the three patterns of sequence
  processing. A computation can be written as a pipeline of them, and
  sequences are the **conventional interface** between the stages.
- A linked list and a Python list offer the same patterns at different
  costs: a Python list indexes in Θ(1) and copies when it is sliced, and a
  linked list shares its rest and walks to reach a position.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
from sicp import pair, first, rest, nil, is_nil

def mystery(s):
    if is_nil(s):
        return nil
    return pair(first(s) + 1, mystery(rest(s)))

print(mystery(pair(1, pair(5, nil))))
```

**2.**

```python
from sicp import pair, first, rest, nil

tail = pair(2, pair(3, nil))
longer = pair(1, tail)
other = pair(9, rest(longer))
print(first(rest(other)), rest(other) == tail, first(rest(rest(longer))))
```

**3.**

```python
tens = [10, 20, 30, 40, 50]
print(tens[1], tens[-1], tens[1:3], tens[:2] + tens[3:])
```

**4.**

```python
tally = 0
for k in range(2, 10, 3):
    tally = tally + k
print(tally, k)
```

**5.**

```python
word = "abstraction"
print(word[0].upper() + word[1:4], len(word.split("t")), "-".join(word[:3]))
```

**6.**

```python
pairs = [(1, "a"), (2, "b"), (3, "c")]
print([letter * n for n, letter in pairs if n != 2])
```

**7.**

```python
from functools import reduce

numbers = [1, 2, 3, 4]
print(reduce(lambda a, b: a - b, numbers, 10))
print(list(map(lambda x: x * 10, filter(lambda x: x % 2 == 0, numbers))))
```

<details>
<summary>Reveal answers</summary>

The last line of each item displays the following. Item 7 has two lines.

```python
>>> print(mystery(pair(1, pair(5, nil))))
pair(2, pair(6, nil))
>>> print(first(rest(other)), rest(other) == tail, first(rest(rest(longer))))
2 True 3
>>> print(tens[1], tens[-1], tens[1:3], tens[:2] + tens[3:])
20 50 [20, 30] [10, 20, 40, 50]
>>> print(tally, k)
15 8
>>> print(word[0].upper() + word[1:4], len(word.split("t")), "-".join(word[:3]))
Abst 3 a-b-s
>>> print([letter * n for n, letter in pairs if n != 2])
['a', 'ccc']
>>> print(reduce(lambda a, b: a - b, numbers, 10))
0
>>> print(list(map(lambda x: x * 10, filter(lambda x: x % 2 == 0, numbers))))
[20, 40]
```

- Item 1: `mystery` has the two cases of a function that builds a list. It
  returns the list of the items of its argument, each increased by 1.
- Item 2: `rest(longer)` is the pair `tail` itself, so `other` shares its
  two pairs: the rest of `other` is `tail`. No pair was copied.
- Item 3: the slice `tens[1:3]` holds the items at positions 1 and 2.
  `tens[:2] + tens[3:]` is the list without the item at position 2.
- Item 4: `range(2, 10, 3)` holds 2, 5, and 8. After the loop, `k` is still
  bound to the last item.
- Item 5: `word[1:4]` is `'bst'`. Splitting at the letter `t` gives the
  three pieces `'abs'`, `'rac'`, and `'ion'`. `join` puts `'-'` between the
  items of the string `'abs'`, which are its characters.
- Item 6: the header unpacks each tuple into `n` and `letter`. The filter
  drops the second tuple, and `letter * n` repeats a string.
- Item 7: `reduce` combines from the left, starting with 10:
  ((((10 - 1) - 2) - 3) - 4) is 0. In the second line, `filter` keeps 2 and
  4, `map` multiplies them by 10, and `list` asks for the items.

</details>

---

## Looking ahead

Exam 5 takes place next week. It covers Week 6 and this week.

A linked list is a pair whose rest is a list. Next week we let the *first*
part be a list as well, and the sequence becomes a **tree**. Functions on
trees call themselves more than once, and so do functions that count the
ways to make change or to climb stairs: **tree recursion** is the subject of
Week 8.
