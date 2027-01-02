# Week 12 Lecture Notes — Iterators and Generators

> Part IV · Modularity and State · Reading: *Composing Programs* 2.8; the
> opening of *SICP* 3.5.1

---

## Student route

- **Core:** take the items of a series one at a time with `iter` and
  `next`; tell an iterable from an iterator; say what a `for` statement
  does; write a generator function with `yield`, also one without end;
  combine generators in a pipeline, with generator functions and with
  generator expressions; write a recursive generator with `yield from`;
  make a class iterable with a method `__iter__`.
- **Practice:** work through the [Week 12 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–14 are Intermediate, like Problem 3; and
  problems 15–16 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–16 when you can. Problems 17 to 19 do not
  ask for a function from a specification. In problem 17 you write the tests
  that tell a right function from wrong ones (Standard). In problem 18 you
  read a function that does not say what it computes, and you write it again
  in another way (Intermediate). In problem 19 you read a program of sixty
  lines or more and add one function to it (Intermediate). The
  [examples](../examples/) are complete programs that you can run and
  change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions:
  [Interleave Two Lists](../../week07/practice/README.md#p08-interleave-two-lists)
  (Week 7, problem 8: walking through two lists with one index) and
  [Reading a Tree](../../week08/practice/README.md#p03-reading-a-tree)
  (Week 8, problem 3: recursive functions on a tree). On the website,
  **Start over** gives the empty starter back.
- **Supporting ideas:** the views of a dictionary, the module
  `itertools`, and a class with a method `__next__` are good to have
  seen. The idea behind them matters more: a series of values need not
  exist all at once. It can be computed one item at a time, when somebody
  asks for the next one.
- **Lisp connection:** boxes marked *Lisp connection* show where SICP
  meets the same question. Its answer, the stream, is the subject of next
  week. The boxes are not examined.

**Examinations.** Exam 8 takes place this week. It covers Weeks 10 and 11:
state and mutation, and objects. The material of this lecture is examined
in Exam 9, in Week 14, together with Week 13.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Get an iterator from a list, a string, a range, or a dictionary with
   `iter`, take its items with `next`, and say what happens when no item
   is left.
2. Tell an iterable from an iterator, and predict programs in which two
   iterators walk over one list or two names are bound to one iterator.
3. Rewrite a `for` statement with `iter`, `next`, and `while`, and use
   the rewriting to explain what a `for` statement does with any object.
4. Say when `map`, `filter`, `zip`, and `enumerate` do their work, and
   why an iterator can be used only once.
5. Write a generator function with `yield`, and trace a generator: when
   its body runs, where it waits, and what its frame keeps.
6. Write a generator without end, take from it what is needed, and
   combine generators in a pipeline.
7. Write a recursive generator with `yield from`, and make a class
   iterable with a generator method `__iter__`.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | What does a `for` statement do? | Walk over lists by hand with `iter` and `next`, and predict programs with shared and separate iterators |
| 2 | How can a function hand over its results one at a time? | Write generator functions with `yield`, also ones that never end |
| 3 | How do generators work together? | Build pipelines, recursive generators over trees, and classes that a `for` statement can walk over |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Iterators

### 1. One item at a time

Since Week 7 a `for` statement has walked over lists, tuples, strings,
ranges, and dictionaries. Last week ended with a question: how can one
statement work with so many kinds of data? The answer starts with two
built-in functions.

```python
>>> s = [10, 20, 30]
>>> it = iter(s)
>>> next(it)
10
>>> next(it)
20
>>> next(it)
30
>>> next(it)
Traceback (most recent call last):
  ...
StopIteration
```

`iter(s)` returns an **iterator** over the list `s`: an object that knows
a place in the list. `next(it)` returns the item at that place and moves
the place one item on. The list does not change. Only the iterator does.

```text
s    [ 10 , 20 , 30 ]
                  ^
                  it        after two calls of next: 30 comes next
```

When no item is left, `next` stops with `StopIteration`. This is not a
mistake of the kind that a `TypeError` reports. It is the way in which an
iterator says "there are no more items", and Week 14 shows how a program
can catch such a signal and go on. Until then we give `next` a second
argument, a value that it returns in place of the signal:

```python
>>> it = iter(s)
>>> next(it, "no more"), next(it, "no more")
(10, 20)
>>> next(it, "no more"), next(it, "no more")
(30, 'no more')
>>> next(it, "no more")
'no more'
```

An iterator that has come to its end stays there. It cannot go back, and
it cannot start again. For a second walk over the list we ask the list for
a new iterator, as the second line of this session did.

`iter` accepts more than lists:

```python
>>> letters = iter("hi")
>>> next(letters), next(letters)
('h', 'i')
>>> numbers = iter(range(5, 8))
>>> next(numbers), next(numbers)
(5, 6)
>>> names = iter({"tea": 35, "milk": 25})
>>> next(names)
'tea'
```

An iterator over a string gives its characters, an iterator over a range
gives its numbers, and an iterator over a dictionary gives its keys, in the
order in which they were put in. Every time the two functions are the
same: `iter` to begin, `next` for each item.

<!-- figure: trace
program:
    s = [10, 20, 30]
    it = iter(s)
    a = next(it)
    b = next(it)
    c = next(it)
    d = next(it, "no more")
run: print(a, b, c, d)
-->

#### Try it now [Core live] — what comes next? (3 minutes)

Predict what the four lines display.

```python
word = iter("cat")
first = next(word)
second = next(word)
```

```text
>>> first + second
>>> next(word)
>>> next(word, "?")
>>> next(word, "?")
```

<details>
<summary>Reveal solution</summary>

```python
>>> first + second
'ca'
>>> next(word)
't'
>>> next(word, "?")
'?'
>>> next(word, "?")
'?'
```

The first two calls of `next` took `"c"` and `"a"`. The third one takes
`"t"`, the last character. After that the iterator is at its end, and
every further call returns the second argument.

</details>

> **Lisp connection.** Week 7 walked along a linked list with a name that
> moved: `s = rest(s)`. Scheme programs call this "cdr-ing down the list".
>
> ```scheme
> (define (for-each proc items)
>   (if (null? items)
>       'done
>       (begin (proc (car items))
>              (for-each proc (cdr items)))))
> ```
>
> In every call `items` names the part of the list that is still to be
> visited. An iterator is that moving name, made into an object: `next(it)`
> does what `(car items)` and the step to `(cdr items)` do together. The
> difference is that the iterator is a thing with state. It can be handed
> to another function, which then goes on where the first one stopped.

### 2. Iterables and iterators

Two words are easy to mix up.

- An **iterable** is a value that `iter` accepts: a list, a tuple, a
  string, a range, a dictionary, a set. It holds a series of items, or it
  can compute one.
- An **iterator** is what `iter` returns and what `next` accepts. It holds
  a place in such a series.

A list is an iterable. It is not an iterator, and `next` says so:

```python
>>> next([10, 20, 30])
Traceback (most recent call last):
  ...
TypeError: 'list' object is not an iterator
>>> iter([10, 20, 30])
<list_iterator object at 0x...>
```

The display of an iterator shows its class and nothing of its place. It is
an object of the kind that Week 11 described: some state, here the list and
a position, and one operation that changes the state.

One list can have many iterators, and each has a place of its own:

```python
>>> s = [1, 2, 3]
>>> a = iter(s)
>>> b = iter(s)
>>> next(a), next(a), next(b)
(1, 2, 1)
>>> c = a
>>> next(c), next(b)
(3, 2)
```

`a` and `b` are two iterators. `c = a` makes no new iterator: it is a
second name for the iterator `a`, as `t = s` was a second name for a list
in Week 10. So `next(c)` continues where `next(a)` stopped.

<!-- figure: trace
program:
    s = [1, 2, 3]
    a = iter(s)
    b = iter(s)
    c = a
    x = next(a)
    y = next(c)
    z = next(b)
run: print(x, y, z)
-->

An iterator is itself an iterable. `iter` of an iterator returns the same
iterator, with its place as it is:

```python
>>> it = iter([1, 2, 3, 4])
>>> next(it)
1
>>> iter(it) is it
True
>>> list(it)
[2, 3, 4]
>>> list(it)
[]
```

So an iterator can stand wherever an iterable can. `list(it)` asks for
`iter(it)`, gets `it` back, and takes every item that is left. The second
`list(it)` finds an iterator at its end and returns an empty list. A list
can be walked over again and again. An iterator is used up by one walk.

| | An iterable, such as a list | An iterator |
|---|---|---|
| `iter(x)` returns | a new iterator at the first item | `x` itself, at its place |
| `next(x)` | is a `TypeError` | returns the next item and moves on |
| It can be walked over | any number of times | once |
| `len(x)` and `x[k]` | work for a sequence | are a `TypeError` |

An iterator does not copy the list. It looks at the list each time it is
asked, so it sees a change that was made in between:

```python
>>> s = [1, 2]
>>> it = iter(s)
>>> next(it)
1
>>> s.append(3)
>>> list(it)
[2, 3]
```

#### Try it now [Core live] — two iterators, three names (4 minutes)

Predict what the three lines display.

```python
days = ["Mon", "Tue", "Wed", "Thu"]
p = iter(days)
q = iter(days)
r = q
next(p)
next(q)
next(r)
```

```text
>>> next(p)
>>> next(q)
>>> list(r)
```

<details>
<summary>Reveal solution</summary>

```python
>>> next(p)
'Tue'
>>> next(q)
'Wed'
>>> list(r)
['Thu']
```

`p` has given one item, so `"Tue"` is its next one. `q` and `r` are one
iterator, which has given two items, so `next(q)` returns `"Wed"`. Then
`list(r)` takes what that same iterator has left.

</details>

> **Supporting.** A dictionary gives its keys to `iter`. Its methods
> `values()` and `items()` return iterables as well, which is why
> `for name, price in prices.items()` works. A dictionary may not change
> its size while an iterator walks over it: Python stops the program with
> `RuntimeError: dictionary changed size during iteration`. A list gives
> no such warning, as the next section shows.

### 3. What a `for` statement does

Here is a `for` statement and the same loop written with `iter` and
`next`. The second form uses `try`, a statement of Week 14.

```python
>>> for x in [10, 20, 30]:
...     print(x)
10
20
30
```

```python preview
it = iter([10, 20, 30])
while True:
    try:
        x = next(it)
    except StopIteration:
        break
    print(x)
```

The `for` statement asks its iterable for an iterator, once. Then it asks
the iterator for the next item, binds the name `x` to it, and runs its
body, again and again. When the iterator gives the signal `StopIteration`,
the loop ends quietly.

With `next` and a second argument we can write the same loop today. We
need a value that tells us "no item is left" and that cannot be an item of
the series. A new list is such a value when we compare with `is`: no item
of any series is this one object.

```python
END = ["the end"]

def show_all(iterable):
    """Print every item of an iterable, as a for statement would."""
    it = iter(iterable)
    x = next(it, END)
    while x is not END:
        print(x)
        x = next(it, END)
```

```python
>>> show_all([10, 20, 30])
10
20
30
>>> show_all("hi")
h
i
>>> show_all({"tea": 35, "milk": 25})
tea
milk
```

`show_all` never asks what kind of value it was given. It sends two
messages, `iter` and `next`, and every value that answers them can stand
after the word `in`. This is the message passing of Week 11: the `for`
statement works with lists, strings, ranges, and dictionaries because each
of them knows how to make an iterator of its own.

The rewriting explains three things that a `for` statement does.

**A loop over an iterator goes on where the iterator is.** The loop calls
`iter`, gets the same iterator back, and takes what is left. If the loop
ends early, the rest stays in the iterator:

```python
>>> it = iter([3, 8, 1, 9, 4])
>>> for x in it:
...     if x > 5:
...         break
>>> x
8
>>> list(it)
[1, 9, 4]
```

<!-- figure: trace
program:
    it = iter([3, 8, 1, 9])
    for x in it:
        if x > 5:
            break
    rest = list(it)
run: print(x, rest)
-->

**A loop over a list sees the list as it is at each step.** The iterator
keeps a position, and the list is free to change under it. Here a loop
tries to remove the even numbers:

```python
>>> s = [2, 4, 6, 7]
>>> for x in s:
...     if x % 2 == 0:
...         s.remove(x)
>>> s
[4, 7]
```

The 4 is still there. When 2 was removed, every item moved one place to the
left, and the iterator, which stood at position 1, found 6 there: it never
saw the 4. Do not add items to a list or remove items from it while a loop
walks over it. Build a new list, or walk over a copy:

```python
>>> s = [2, 4, 6, 7]
>>> [x for x in s if x % 2 == 1]
[7]
>>> for x in list(s):
...     if x % 2 == 0:
...         s.remove(x)
>>> s
[7]
```

**The name of the loop is bound by `next`.** After the loop the name still
has its last value, as the `x` of the loop with `break` showed, and when
the iterable is empty the name is never bound at all.

#### Try it now [Core live] — a loop by hand (5 minutes)

Write `total_of(iterable)`, which returns the sum of the numbers of an
iterable. Use `iter`, `next`, and `while`, and no `for` statement and no
`sum`.

```text
>>> total_of([4, 5, 6])
15
>>> total_of(range(101))
5050
>>> total_of([])
0
```

<details>
<summary>Reveal solution</summary>

```python
def total_of(iterable):
    """Return the sum of the numbers of an iterable."""
    it = iter(iterable)
    result = 0
    x = next(it, END)
    while x is not END:
        result = result + x
        x = next(it, END)
    return result
```

```python
>>> total_of([4, 5, 6])
15
>>> total_of(range(101))
5050
>>> total_of([])
0
```

The call of `next` appears twice: once before the loop, to get the first
item, and once at the end of the body, to get the one after. The second
argument could not be `0` or `None` here, because `0` may be an item, and
a function for any iterable should not guess what its items are.

</details>

### 4. An iterator is used once

`list` is not the only function that takes all the items. Every function
that accepts an iterable works as a `for` statement does, with `iter` and
`next`, and so it uses an iterator up:

```python
>>> it = iter([4, 7, 1, 9])
>>> max(it)
9
>>> sum(it)
0
>>> sorted(it)
[]
```

`max` walked to the end. For `sum` and `sorted` nothing was left, and
neither of them reported an error: an iterator at its end looks like an
empty series.

The operator `in` searches from the place of the iterator, and it stops as
soon as it has found the value:

```python
>>> it = iter([1, 2, 3, 4, 5])
>>> 3 in it
True
>>> next(it)
4
>>> 2 in it
False
>>> list(it)
[]
```

The first search took 1, 2, and 3. The second search looked for a 2 among
the items that were left, did not find one, and took them all.

A function that walks over its argument twice is therefore right for a
list and wrong for an iterator:

```python
def spread(numbers):
    """Return the difference between the largest and the smallest number."""
    return max(numbers) - min(numbers)
```

```python
>>> spread([3, 9, 4])
6
>>> spread(iter([3, 9, 4]))
Traceback (most recent call last):
  ...
ValueError: min() iterable argument is empty
```

`max` used the iterator up, and `min` found nothing. This time Python
reported it. Often there is no error, only a wrong result, as the `sum`
above showed. A function that needs two walks makes a list first:

```python
def spread(numbers):
    """Return the difference between the largest and the smallest number."""
    numbers = list(numbers)
    return max(numbers) - min(numbers)
```

```python
>>> spread(iter([3, 9, 4]))
6
```

The statement of a problem says whether an argument is a sequence, which
can be indexed and walked over many times, or any iterable, which may be
an iterator. From this week on, read that sentence with care.

#### Try it now [Core live] — what is left? (4 minutes)

Predict what the last line displays.

```python
it = iter(range(1, 7))
first = next(it)
found = 4 in it
rest = sum(it)
```

```text
>>> first, found, rest
```

<details>
<summary>Reveal solution</summary>

```python
>>> first, found, rest
(1, True, 11)
```

`range(1, 7)` holds 1 to 6. `next` takes the 1. The search for 4 takes 2,
3, and 4, and stops. For `sum` the items 5 and 6 are left.

</details>

---

## Hour 2 — Generators

### 5. Built-in functions that wait

Week 7 said that `map` and `filter` do not return lists, and promised an
explanation for this week. They return iterators.

```python
def loud_square(x):
    """Return the square of x, and print a line when the work is done."""
    print("squaring", x)
    return x * x
```

```python
>>> m = map(loud_square, [1, 2, 3])
>>> next(m)
squaring 1
1
>>> next(m)
squaring 2
4
>>> list(m)
squaring 3
[9]
```

The first line printed nothing: `map` did no work when it was called. It
returned an iterator that remembers the function and has an iterator over
the list. Each `next` takes one item from the list and applies the
function to it. A value that does its work when it is asked, and not
before, is called **lazy**.

`filter`, `zip`, and `enumerate` are lazy in the same way, and each of them
accepts any iterable, also another iterator:

```python
>>> pairs = zip("abc", [1, 2, 3])
>>> next(pairs)
('a', 1)
>>> numbered = enumerate(["tea", "milk"])
>>> next(numbered), next(numbered)
((0, 'tea'), (1, 'milk'))
>>> odd = filter(lambda x: x % 2 == 1, range(10))
>>> next(odd), next(odd), next(odd)
(1, 3, 5)
```

<!-- figure: trace
program:
    s = [3, -4, 5]
    m = map(abs, s)
    a = next(m)
    b = next(m)
    rest = list(m)
run: print(a, b, rest)
-->

A range is not an iterator. It is an iterable that computes its numbers
from a start, an end, and a step, so it has a length, it can be indexed,
and it can be walked over many times.

Why should a function wait? Because the work that nobody asks for is never
done. SICP opens its section on streams with this example: find the second
prime number between 10,000 and 1,000,000. Here is `is_prime` of Week 7,
which now also notes every number that it tests.

```python
tested = []

def is_prime(n):
    """Return True if the integer n is a prime number."""
    tested.append(n)
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d = d + 1
    return True
```

```python
>>> primes = filter(is_prime, range(10000, 1000000))
>>> next(primes)
10007
>>> next(primes)
10009
>>> len(tested)
10
```

Ten numbers were tested, 10000 to 10009. The list comprehension
`[n for n in range(10000, 1000000) if is_prime(n)][1]` gives the same
answer after it has tested all 990,000 numbers and built a list of more
than 77,000 primes, of which it uses one.

> **Lisp connection.** This is the program of SICP section 3.5.1:
>
> ```scheme
> (car (cdr (filter prime?
>                   (enumerate-interval 10000 1000000))))
> ```
>
> With lists, the book says, "this expression does find the second prime,
> but the computational overhead is outrageous". The elegant program that
> is built from `enumerate`, `filter`, and `map` (the signal-flow view of
> Week 7) seems to cost far more than a loop that stops in time. SICP then
> shows that the choice is not necessary: with *streams* the program keeps
> its form and does the work of the loop. Python's lazy `filter` gave us
> the same economy just now. Week 13 builds streams and compares them with
> iterators.

A lazy value is an iterator, with everything that section 4 said: it is
used once.

```python
>>> squares = map(lambda x: x * x, [1, 2, 3])
>>> sum(squares)
14
>>> sum(squares)
0
```

When you need the results twice, or need to index them, make a list:
`list(map(...))`, or a list comprehension.

#### Try it now [Core live] — when is the work done? (4 minutes)

Predict everything that the five lines display.

```python
def loud_double(x):
    print("doubling", x)
    return 2 * x
```

```text
>>> doubles = map(loud_double, [5, 6, 7, 8])
>>> next(doubles)
>>> for y in doubles:
...     if y > 12:
...         break
>>> y
>>> list(doubles)
```

<details>
<summary>Reveal solution</summary>

```python
>>> doubles = map(loud_double, [5, 6, 7, 8])
>>> next(doubles)
doubling 5
10
>>> for y in doubles:
...     if y > 12:
...         break
doubling 6
doubling 7
>>> y
14
>>> list(doubles)
doubling 8
[16]
```

The call of `map` displays nothing, because no work is done yet. Each
question for an item doubles one number: `next` asks once, the loop asks
twice and then ends, and `list` asks for what is left. If the last line
were missing, 8 would never be doubled.

</details>

### 6. Generator functions

The iterators so far came from Python. Now we write our own. Here is a
function of a new kind, and what a call of it gives:

```python
def countdown(n):
    """Yield n, n - 1, ..., 1."""
    while n > 0:
        yield n
        n = n - 1
```

```python
>>> c = countdown(3)
>>> c
<generator object countdown at 0x...>
>>> next(c)
3
>>> next(c)
2
>>> next(c)
1
>>> next(c, "lift-off")
'lift-off'
```

A function whose body contains the word `yield` is a **generator
function**. Calling it does not run its body. The call evaluates its
arguments, as every call does, and returns a **generator**, which is an
iterator. The body runs when the generator is asked for items:

- Each `next` runs the body up to the next `yield`. The value of the
  expression after `yield` is the item that `next` returns.
- Then the body **waits** at that `yield`. Its frame is kept, with the
  values of its names and the place where it stopped.
- The following `next` goes on from that place, with the frame as it was.
- When the body comes to its end, or to a `return` statement, the
  generator is finished: `next` gives the signal `StopIteration`.

A generator function that prints shows when its body runs:

```python
def chatty():
    """Yield 1 and 2, and say what happens in between."""
    print("started")
    yield 1
    print("between")
    yield 2
    print("finished")
```

```python
>>> g = chatty()
>>> x = next(g)
started
>>> x
1
>>> next(g)
between
2
>>> next(g, "nothing left")
finished
'nothing left'
```

The call `chatty()` printed nothing. The first `next` ran the body up to
`yield 1`. The second went on after that line, up to `yield 2`. The third
ran the rest, found no other `yield`, and the generator was finished.

A frame that waits is new. Until now a frame lived from the call of its
function to the return, and the frames formed a stack: the one that was
made last ended first. The frame of a generator begins its work at the
first `next`, and between two calls of `next` it is neither running nor
gone. Two generators of one function have two frames, each with a name
`n` of its own:

```python
>>> c = countdown(2)
>>> d = countdown(9)
>>> next(c), next(d), next(c)
(2, 9, 1)
>>> next(d), next(c, "done")
(8, 'done')
```

<!-- figure: trace
function: countdown
program:
    c = countdown(2)
    d = countdown(9)
    a = next(c)
    b = next(d)
    e = next(c)
    f = next(c, "done")
run: print(a, b, e, f)
-->

Compare this with `make_counter` of Week 10. There a function kept a
number between its calls in the frame of the function that had created it,
and it needed `nonlocal` to change it. A generator keeps its state in its
own frame, as ordinary local names. That is the convenience of `yield`: a
loop that produces a series can be written as a loop, and it still hands
over its items one at a time.

A generator is an iterator, so it can stand wherever an iterable can:

```python
>>> for k in countdown(3):
...     print(k)
3
2
1
>>> list(countdown(5))
[5, 4, 3, 2, 1]
>>> sum(countdown(100))
5050
>>> 3 in countdown(5), 7 in countdown(5)
(True, False)
```

#### Try it now [Core live] — halves (5 minutes)

Write the generator function `halves(n)`, which yields the positive
integer `n`, then `n // 2`, then half of that, and so on, down to 1.

```text
>>> list(halves(20))
[20, 10, 5, 2, 1]
>>> list(halves(1))
[1]
>>> h = halves(100)
>>> next(h), next(h)
(100, 50)
```

<details>
<summary>Reveal solution</summary>

```python
def halves(n):
    """Yield n, n // 2, n // 4, ..., down to 1."""
    while n >= 1:
        yield n
        n = n // 2
```

```python
>>> list(halves(20))
[20, 10, 5, 2, 1]
>>> list(halves(1))
[1]
>>> h = halves(100)
>>> next(h), next(h)
(100, 50)
```

The body is the loop that would print these numbers, with `yield` in
place of `print`. The name `n` belongs to the frame of the generator, so
it keeps its value while the generator waits.

</details>

### 7. From a list to a generator

Many functions since Week 7 have this form: start with an empty list,
append in a loop, return the list. Such a function becomes a generator
function when each `append` is replaced by a `yield`, and the list and the
`return` are left out:

```python
def divisors_list(n):
    """Return the list of the positive integers that divide n."""
    result = []
    for d in range(1, n + 1):
        if n % d == 0:
            result.append(d)
    return result

def divisors(n):
    """Yield the positive integers that divide n, in increasing order."""
    for d in range(1, n + 1):
        if n % d == 0:
            yield d
```

```python
>>> divisors_list(12)
[1, 2, 3, 4, 6, 12]
>>> list(divisors(12))
[1, 2, 3, 4, 6, 12]
>>> big = divisors(10 ** 12)
>>> next(big), next(big), next(big)
(1, 2, 4)
```

`divisors_list(10 ** 12)` would test a million million numbers before it
returned anything. The generator hands over each divisor as soon as it is
found, and the user decides how far to go.

A `return` statement in a generator function ends the generator. It needs
no value:

```python
def digits(n):
    """Yield the digits of the integer n >= 0, the last digit first."""
    if n == 0:
        yield 0
        return
    while n > 0:
        yield n % 10
        n = n // 10
```

```python
>>> list(digits(2027))
[7, 2, 0, 2]
>>> list(digits(0))
[0]
```

For 0 the generator yields one digit and ends at the `return`. Without
that line the body would go on to the loop, which does nothing for 0, and
the result would be the same here: a `return` is needed only when
statements follow that must not run.

Two mistakes are common in the first week with generators.

```python
>>> d = divisors(12)
>>> sum(d), sum(d)
(28, 0)
>>> len(list(divisors(12)))
6
```

A generator is an iterator, so it is used once. For a second walk, call
the generator function again: every call makes a new generator. And a
generator has no length and no index. Make a list when you need them, as
the last line does, and only when the series is short enough to keep.

#### Try it now [Core live] — positions, one at a time (5 minutes)

`positions` of Week 7 returned a list. Write it as a generator function:
`positions(target, items)` yields every index at which `target` occurs in
the sequence `items`.

```text
>>> list(positions(1, [3, 1, 4, 1, 5]))
[1, 3]
>>> list(positions("a", "banana"))
[1, 3, 5]
>>> next(positions(9, [3, 1, 4]), "not there")
'not there'
```

<details>
<summary>Reveal solution</summary>

```python
def positions(target, items):
    """Yield every index at which target occurs in the sequence items."""
    for k, item in enumerate(items):
        if item == target:
            yield k
```

```python
>>> list(positions(1, [3, 1, 4, 1, 5]))
[1, 3]
>>> list(positions("a", "banana"))
[1, 3, 5]
>>> next(positions(9, [3, 1, 4]), "not there")
'not there'
```

The last line is a useful idiom: `next` with a second argument asks a
generator for its first item, and gets the second argument when there is
none. It finds the first position without looking for the others.

</details>

### 8. Generators without end

A list has an end. A generator need not have one:

```python
def naturals():
    """Yield 0, 1, 2, ... without end."""
    k = 0
    while True:
        yield k
        k = k + 1
```

```python
>>> n = naturals()
>>> next(n), next(n), next(n)
(0, 1, 2)
```

The loop `while True` never ends, and that is no mistake: the body runs
only as far as somebody asks. But never hand such a generator to a
function that takes all the items. `list(naturals())` would run until the
memory of the computer is full.

```python skip
list(naturals())       # never ends
```

What we need is a function that takes a given number of items and then
stops asking:

```python
def take(n, iterable):
    """Return a list of the first n items of an iterable.

    If the iterable has fewer than n items, return all of them.
    """
    it = iter(iterable)
    result = []
    while len(result) < n:
        x = next(it, END)
        if x is END:
            return result
        result.append(x)
    return result
```

```python
>>> take(5, naturals())
[0, 1, 2, 3, 4]
>>> take(3, "generator")
['g', 'e', 'n']
>>> take(10, [1, 2])
[1, 2]
```

`take` asks for exactly `n` items, and it works for every iterable. With
it we can look at the beginning of any series.

```python
def fibs():
    """Yield the Fibonacci numbers 0, 1, 1, 2, 3, 5, ... without end."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b
```

```python
>>> take(12, fibs())
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
```

Compare `fibs` with `fib_iter` of Week 8, which had the same two names
and the same step, in a loop that ran `n` times. The generator has no
`n`. It describes the whole series, and the question "how many?" is left
to the user. One user wants the first twelve numbers. Another wants
the first number above a thousand:

```python
>>> for f in fibs():
...     if f > 1000:
...         break
>>> f
1597
```

<!-- figure: trace
function: fibs
program:
    for f in fibs():
        if f > 4:
            break
run: print(f)
-->

A third wants every prime number, as many as will be needed:

```python
def primes():
    """Yield the prime numbers 2, 3, 5, 7, ... without end."""
    for n in naturals():
        if is_prime(n):
            yield n
```

```python
>>> take(10, primes())
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

A `for` statement over a series without end is a loop without end, and
the `yield` in its body makes it wait after each prime. Here one generator
takes its items from another: `primes` asks `naturals` for numbers one at
a time, and nobody ever holds a list.

Functions that stop at the first answer work with a generator without
end, too. `any` returns `True` at the first item that is true, and asks
for no more (it is lazy as `or` is, Week 2):

```python
>>> any(f > 1000 and f % 2 == 0 for f in fibs())
True
```

The expression in the brackets is a generator expression, which the next
section explains. If no Fibonacci number had the property, this line would
never end.

> **Lisp connection.** SICP section 3.5.2 defines the integers as a
> stream without end:
>
> ```scheme
> (define (integers-starting-from n)
>   (cons-stream n (integers-starting-from (+ n 1))))
>
> (define integers (integers-starting-from 1))
> ```
>
> A stream is a list whose rest is not computed until somebody asks for
> it, so this recursion without a base case does no harm. `naturals` says
> the same with a loop and a frame that waits. The two mechanisms differ in
> one important point: a stream can be read again from its beginning, and
> a generator cannot. Week 13 builds streams in Python and looks at the
> difference.

#### Try it now [Core live] — powers without end (4 minutes)

Write the generator function `powers_of(b)`, which yields 1, `b`, `b²`,
`b³`, and so on, without end. Then use `take` to list the first eight
powers of 2.

```text
>>> take(8, powers_of(2))
[1, 2, 4, 8, 16, 32, 64, 128]
>>> take(4, powers_of(10))
[1, 10, 100, 1000]
```

<details>
<summary>Reveal solution</summary>

```python
def powers_of(b):
    """Yield 1, b, b ** 2, b ** 3, ... without end."""
    power = 1
    while True:
        yield power
        power = power * b
```

```python
>>> take(8, powers_of(2))
[1, 2, 4, 8, 16, 32, 64, 128]
>>> take(4, powers_of(10))
[1, 10, 100, 1000]
```

The generator keeps one number, the last power, and makes the next one
from it with one multiplication. A function that returned the `k`-th power
would start from 1 at every call.

</details>

---

## Hour 3 — Generators that work together

### 9. Pipelines

A generator function can take an iterable as its argument and yield a
changed series. Here are `map` and `filter`, written by us:

```python
def apply_to_each(f, iterable):
    """Yield f(x) for every item x of the iterable."""
    for x in iterable:
        yield f(x)

def keep_if(test, iterable):
    """Yield the items of the iterable for which test returns a true value."""
    for x in iterable:
        if test(x):
            yield x
```

```python
>>> odd = keep_if(lambda x: x % 2 == 1, naturals())
>>> squares = apply_to_each(lambda x: x * x, odd)
>>> take(5, squares)
[1, 9, 25, 49, 81]
```

The first two lines did no work. They built a **pipeline** of three
generators: `squares` takes its items from `odd`, and `odd` takes its
items from `naturals()`. Then `take` asked `squares` five times. Each
question travelled down the pipeline, and one number travelled back up.
This is the signal-flow picture of Week 7 again, enumerate, filter, map,
accumulate, but now the first box produces a series without end, and no
box ever holds a list.

One item passes through the whole pipeline before the next one starts. A
generator that prints what passes through it makes this visible:

```python
def loud(label, iterable):
    """Yield the items of the iterable, and print each one with a label."""
    for x in iterable:
        print(label, x)
        yield x
```

```python
>>> pipe = loud("out", apply_to_each(lambda x: 10 * x, loud("in", [1, 2, 3])))
>>> next(pipe)
in 1
out 10
10
>>> next(pipe)
in 2
out 20
20
```

With lists, all three numbers would go in before the first one came out.

A generator may keep something between its items. This one keeps a sum:

```python
def totals(iterable):
    """Yield the running totals of the numbers of an iterable."""
    total = 0
    for x in iterable:
        total = total + x
        yield total
```

```python
>>> list(totals([3, 1, 4, 1, 5]))
[3, 4, 8, 9, 14]
>>> take(6, totals(naturals()))
[0, 1, 3, 6, 10, 15]
>>> take(5, totals(keep_if(lambda x: x % 2 == 1, naturals())))
[1, 4, 9, 16, 25]
```

The last line says that the sums of the first odd numbers are the
squares, and it says so for as many of them as anybody wants to see.

For a short map or filter, Python has a notation that needs no `def`: a
**generator expression**. It is a list comprehension in round brackets.

```python
>>> [x * x for x in range(4)]
[0, 1, 4, 9]
>>> (x * x for x in range(4))
<generator object <genexpr> at 0x...>
>>> squares = (x * x for x in naturals() if x % 2 == 1)
>>> take(5, squares)
[1, 9, 25, 49, 81]
```

A list comprehension computes all its items at once and returns a list. A
generator expression returns a generator, which computes an item when it
is asked. When a generator expression is the only argument of a call, its
brackets can be left out:

```python
>>> sum(x * x for x in range(1, 11))
385
>>> max(len(word) for word in ["to", "be", "or", "not"])
3
```

<!-- figure: trace
function: naturals
program:
    odd = (x for x in naturals() if x % 2 == 1)
    squares = (x * x for x in odd)
    a = next(squares)
    b = next(squares)
run: print(a, b)
-->

> **Supporting.** The module `itertools` of Python's library holds many
> generators of this kind, ready to use: `count()` is our `naturals()`,
> `islice(iterable, n)` yields what `take` returns, and `chain`,
> `takewhile`, `accumulate`, and `zip_longest` are other useful ones. Use
> them in your own programs. The practice problems of this week ask you
> to write such generators yourself, so they do not allow the module.

#### Try it now [Core live] — skip the beginning (5 minutes)

Write the generator function `skip(n, iterable)`, which yields the items
of the iterable that come after the first `n`. It should work for an
iterator without end.

```text
>>> list(skip(2, "generator"))
['n', 'e', 'r', 'a', 't', 'o', 'r']
>>> take(3, skip(10, naturals()))
[10, 11, 12]
>>> list(skip(5, [1, 2]))
[]
```

<details>
<summary>Reveal solution</summary>

```python
def skip(n, iterable):
    """Yield the items of the iterable that come after the first n."""
    it = iter(iterable)
    for _ in range(n):
        next(it, END)
    for x in it:
        yield x
```

```python
>>> list(skip(2, "generator"))
['n', 'e', 'r', 'a', 't', 'o', 'r']
>>> take(3, skip(10, naturals()))
[10, 11, 12]
>>> list(skip(5, [1, 2]))
[]
```

The function makes one iterator and uses it in two loops. The first loop
takes `n` items and throws them away; the second argument of `next` keeps
it quiet when the series is shorter than that. The second loop goes on
where the first one stopped, because a `for` statement over an iterator
takes what is left in it.

</details>

### 10. Generators that call themselves

The statement `yield from` hands on every item of an iterable:

```python
def there_and_back(n):
    """Yield 1, 2, ..., n, and then n, ..., 2, 1."""
    yield from range(1, n + 1)
    yield from countdown(n)
```

```python
>>> list(there_and_back(3))
[1, 2, 3, 3, 2, 1]
```

`yield from iterable` is short for a loop, `for x in iterable: yield x`.
It is most useful when the iterable is another generator, and above all
when it is a generator of the same function. Here is the class `Tree` of
last week, and a generator that walks through a tree:

```python
class Tree:
    """A tree: a label and a list of branches, which are trees."""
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
    """Yield the labels of the tree t: its own label, then branch by branch."""
    yield t.label
    for b in t.branches:
        yield from labels(b)
```

```python
>>> t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
>>> list(labels(t))
[1, 2, 4, 5, 3]
>>> walk = labels(t)
>>> next(walk), next(walk), next(walk)
(1, 2, 4)
```

Read the body as a sentence: the labels of a tree are its own label and
then the labels of each branch. Each call of `labels` makes a generator
for one subtree, and `yield from` hands on what the generator of a branch
yields. When `walk` has yielded the 4, three generators wait, one inside
the other: one for the whole tree, one for its first branch, and one for
the leaf 4. Their frames hold the path from the root to that leaf. In
Week 8 the stack of frames of a recursive function held such a path
during one call. Here the path is kept between the calls of `next`.

<!-- figure: trace
class: Tree
function: labels
given: __init__, __repr__, is_leaf
program:
    t = Tree(1, [Tree(2, [Tree(4)]), Tree(3)])
    walk = labels(t)
    a = next(walk)
    b = next(walk)
    c = next(walk)
    rest = list(walk)
run: print(a, b, c, rest)
-->

The recursive call needs its `yield from`. Without it the call makes a
generator, and nobody asks that generator for anything:

```python
def labels_lost(t):
    """A wrong version of labels: the generators of the branches are not used."""
    yield t.label
    for b in t.branches:
        labels_lost(b)
```

```python
>>> list(labels_lost(t))
[1]
```

Python reports no error here, so look for this mistake when a recursive
generator yields too little. A plain `yield labels(b)` is the other wrong
form: it yields the generator itself, as one item, and not its labels.

The functions of Week 8 that returned a list of all solutions become lazy
in the same way. `subsets` returned a list of 2ⁿ lists. As a generator it
yields one subset at a time:

```python
def subsets(s):
    """Yield every subset of the list s. A subset is a list."""
    if len(s) == 0:
        yield []
    else:
        for rest in subsets(s[1:]):
            yield rest
            yield [s[0]] + rest
```

```python
>>> list(subsets([1, 2, 3]))
[[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
```

The idea is that of Week 8: every subset of the rest is a subset, and it
is one more subset with the first item put in front. The generator
yields the two as soon as it has received one subset of the rest, so the
order differs from that of Week 8, and no list of all subsets exists at
any time. A list of 30 numbers has more than a thousand million subsets.
We can still search among them, as long as the search ends early:

```python
>>> numbers = list(range(1, 31))
>>> next(group for group in subsets(numbers) if sum(group) == 100)
[1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14]
```

The generator expression is a filter over all the subsets, and `next`
asks it for its first item. The search looked at 16,368 subsets and
stopped. The same change makes `permutations` lazy:

```python
def permutations(s):
    """Yield every order of the items of the list s. No two items are equal."""
    if len(s) == 0:
        yield []
    for k in range(len(s)):
        for rest in permutations(s[:k] + s[k + 1:]):
            yield [s[k]] + rest
```

```python
>>> list(permutations([1, 2, 3]))
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
>>> take(2, permutations(list(range(1, 13))))
[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 11]]
```

Twelve items have 479,001,600 orders. The list of them would not fit in
the memory of a laptop, and its first two items are there at once.

#### Try it now [Core live] — the leaves of a tree (5 minutes)

Write the generator function `leaves(t)`, which yields the labels of the
leaves of the tree `t`, from left to right.

```text
>>> t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
>>> list(leaves(t))
[4, 5, 3]
>>> next(leaves(t))
4
>>> list(leaves(Tree(7)))
[7]
```

<details>
<summary>Reveal solution</summary>

```python
def leaves(t):
    """Yield the labels of the leaves of the tree t, from left to right."""
    if t.is_leaf():
        yield t.label
    for b in t.branches:
        yield from leaves(b)
```

```python
>>> t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
>>> list(leaves(t))
[4, 5, 3]
>>> next(leaves(t))
4
>>> list(leaves(Tree(7)))
[7]
```

A leaf yields its label. Any other tree yields nothing of its own and
hands on the leaves of its branches. For a leaf the loop has nothing to
do, so no `else` is needed. `next(leaves(t))` finds the first leaf and
visits only the nodes on the way to it.

</details>

### 11. Classes that a `for` statement can walk over

What does `iter(x)` do with its argument? It calls a method of it. As
`len(x)` calls `x.__len__()` and `x + y` calls `x.__add__(y)` (Week 11),
`iter(x)` calls `x.__iter__()`, and `next(it)` calls `it.__next__()`:

```python
>>> it = [10, 20].__iter__()
>>> it.__next__()
10
>>> next(it)
20
```

These are the two messages of the `for` statement, under their real
names. So an object of a class of ours becomes an iterable when the class
has a method `__iter__` that returns an iterator. The easiest way to
write such a method is as a generator: then every call of it returns a
new generator. Here is `Link` of last week with one more method.

```python
class Link:
    """A linked list: a first item and the rest of the list."""
    empty = ()
    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest
    def __repr__(self):
        if self.rest is Link.empty:
            return f"Link({repr(self.first)})"
        return f"Link({repr(self.first)}, {repr(self.rest)})"
    def __iter__(self):
        s = self
        while s is not Link.empty:
            yield s.first
            s = s.rest
```

```python
>>> s = Link(3, Link(1, Link(4)))
>>> for x in s:
...     print(x)
3
1
4
>>> list(s), sum(s), max(s), 4 in s
([3, 1, 4], 8, 4, True)
>>> a, b, c = s
>>> a + b + c
8
>>> [x * y for x in s for y in s if x < y]
[12, 3, 4]
```

The loop of `__iter__` is the walk along a linked list of Week 11, with a
`yield` in it. This one method gave the class everything that is built on
`iter` and `next`: the `for` statement, `list`, `sum`, `max`, the
operator `in`, and the assignment to several names. In the last line two
loops walk over `s` at the same time. Each of them called `__iter__` and
has a generator of its own, so they do not disturb each other.

<!-- figure: trace
class: Link
given: __init__, __repr__
program:
    s = Link(3, Link(1, Link(4)))
    total = 0
    for x in s:
        total = total + x
run: print(total)
-->

An object with such a method is an iterable, as a list is: it can be
walked over many times. The generator of `countdown` in section 6 was an
iterator, and it could be used once. A class brings the two together:

```python
class Countdown:
    """The numbers start, start - 1, ..., 1."""
    def __init__(self, start):
        self.start = start
    def __iter__(self):
        n = self.start
        while n > 0:
            yield n
            n = n - 1
```

```python
>>> numbers = Countdown(3)
>>> list(numbers), list(numbers)
([3, 2, 1], [3, 2, 1])
>>> g = countdown(3)
>>> list(g), list(g)
([3, 2, 1], [])
```

`numbers` is no walk. It holds what is needed to begin one, the number 3,
and every `list`, every `for` statement begins a new walk with a new
generator. `g` is one walk, and it is over after the first `list`.

> **Supporting.** An iterator can also be written by hand, as a class
> with a method `__next__` that returns the next item and gives the
> signal `StopIteration` at the end. It needs the statement `raise` of
> Week 14:
>
> ```python preview
> class CountdownIterator:
>     def __init__(self, start):
>         self.n = start
>     def __iter__(self):
>         return self
>     def __next__(self):
>         if self.n == 0:
>             raise StopIteration
>         self.n = self.n - 1
>         return self.n + 1
> ```
>
> The state is an attribute, and each call of `__next__` has to find out
> from it where the work stopped. A generator function writes such a class
> for us: its frame is the state, and the place of the `yield` is
> remembered without any code of ours.

#### Try it now [Core live] — a tree in a `for` statement (5 minutes)

Give the class `Tree` a method `__iter__`, so that a tree yields its
labels in the order of `labels`.

```text
>>> t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
>>> list(t)
[1, 2, 4, 5, 3]
>>> max(t), sum(t), 5 in t
(5, 15, True)
>>> [x for x in t if x % 2 == 0]
[2, 4]
```

<details>
<summary>Reveal solution</summary>

```python
class Tree:
    """A tree: a label and a list of branches, which are trees."""
    def __init__(self, label, branches=()):
        self.label = label
        self.branches = list(branches)
    def is_leaf(self):
        return len(self.branches) == 0
    def __repr__(self):
        if self.is_leaf():
            return f"Tree({repr(self.label)})"
        return f"Tree({repr(self.label)}, {repr(self.branches)})"
    def __iter__(self):
        yield self.label
        for b in self.branches:
            yield from b
```

```python
>>> t = Tree(1, [Tree(2, [Tree(4), Tree(5)]), Tree(3)])
>>> list(t)
[1, 2, 4, 5, 3]
>>> max(t), sum(t), 5 in t
(5, 15, True)
>>> [x for x in t if x % 2 == 0]
[2, 4]
```

`yield from b` needs an iterable, and the branch `b` is a tree, which is
an iterable now. So `yield from` calls `b.__iter__()` for us, and the
recursion of `labels` is hidden in that call.

</details>

### 12. What an iterator costs

An iterator is an object with state, and `next` changes that state. So
`next` is no function in the sense of Week 1, where a call with the same
argument always had the same value:

```python
>>> s = [1, 2, 3]
>>> s[0] + s[0]
2
>>> it = iter(s)
>>> next(it) + next(it)
3
```

Everything that Week 10 said about state holds for iterators. The order
of the calls matters. Two names for one iterator share its place. A
function that receives an iterator and takes items from it has changed
something that its caller can see. The mistakes of this week come from
there: an iterator that was used up by an earlier line, and a second walk
that finds nothing.

| | A list | A generator |
|---|---|---|
| Its items | all exist, in the memory | are computed one at a time |
| The work is done | when the list is built | when an item is asked for |
| It can be walked over | many times | once |
| `len`, an index, a slice | yes | no |
| A series without end | is not possible | is possible |

Use a list when the items are needed more than once, or in another order
than they come. Use a generator when the series is long or has no end,
when only its beginning may be needed, or when each item is used once and
then forgotten.

Laziness has been bought at a price here: the series can be read once.
That price is not necessary. A lazy series can also be a *value*, which
is computed as far as somebody has asked and can then be read again like
a list. SICP calls it a stream, and it is the subject of next week.

---

## Summary

- An **iterator** is an object with a place in a series. `iter(x)` returns
  an iterator over the **iterable** `x`, and `next(it)` returns the next
  item and moves on. At the end `next` gives the signal `StopIteration`,
  or returns its second argument.
- A `for` statement calls `iter` once and `next` again and again. It works
  with every value that answers these two messages, and so do `list`,
  `sum`, `max`, `sorted`, `in`, and the other functions that take an
  iterable.
- An iterator is used **once**. `iter` of an iterator is the iterator
  itself, two names for one iterator share its place, and a second walk
  finds nothing. A function that walks twice makes a list first.
- `map`, `filter`, `zip`, and `enumerate` are **lazy**: they return
  iterators, and the work for an item is done when the item is asked for.
- A **generator function** has `yield` in its body. A call of it returns a
  generator and runs nothing. Each `next` runs the body to the next
  `yield`, where the frame waits with its names and its place.
- A generator may have **no end**, because it computes only what is asked
  for. The generator describes the series, and the user decides how much
  of it to take.
- Generators combine into **pipelines**, in which one item at a time
  passes through all the stages. A generator expression is a short
  notation for a map and a filter.
- `yield from` hands on the items of another iterable. With it a
  generator can call itself, and a recursive walk through a tree or
  through all subsets becomes a series that is produced on demand.
- A class whose method `__iter__` is a generator is an iterable: its
  objects can stand in a `for` statement, and every walk gets a generator
  of its own.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
trail = iter([5, 6, 7])
head = next(trail)
following = next(trail)
remainder = sum(trail)
after = next(trail, "nothing")
print(head, following, remainder, after)
```

**2.**

```python
row = [1, 2, 3, 4]
left = iter(row)
right = iter(row)
same = left
picks = [next(left), next(same), next(right), next(left)]
unread = list(right)
print(picks, unread)
```

**3.**

```python
feed = iter("abcdef")
for mark in feed:
    if mark == "c":
        break
later = "".join(feed)
print(mark, later)
```

**4.**

```python
line = [2, 2, 3, 4, 4]
for value in line:
    if value % 2 == 0:
        line.remove(value)
print(line)
```

**5.**

```python
log = []

def noisy(x):
    log.append(x)
    return 10 * x

jobs = map(noisy, [1, 2, 3])
before = len(log)
first_job = next(jobs)
print(before, first_job, log)
```

**6.**

```python
def steps(start):
    while True:
        yield start
        start = start + 2

odd_steps = steps(1)
even_steps = steps(0)
mixed = [next(odd_steps), next(odd_steps), next(even_steps), next(odd_steps)]
print(mixed)
```

**7.**

```python
notes = []

def stages():
    notes.append("start")
    yield "a"
    notes.append("middle")
    yield "b"
    notes.append("end")

run = stages()
size_before = len(notes)
got = next(run)
size_after = len(notes)
others = list(run)
print(size_before, got, size_after, others, notes)
```

**8.**

```python
def nest(n):
    if n > 0:
        yield n
        yield from nest(n - 1)
        yield n

shape = list(nest(3))
cubes = (k ** 3 for k in range(4))
sums = [sum(cubes), sum(cubes)]
print(shape, sums)
```

<details>
<summary>Reveal answers</summary>

```python
>>> print(head, following, remainder, after)
5 6 7 nothing
>>> print(picks, unread)
[1, 2, 1, 3] [2, 3, 4]
>>> print(mark, later)
c def
>>> print(line)
[2, 3, 4]
>>> print(before, first_job, log)
0 10 [1]
>>> print(mixed)
[1, 3, 0, 5]
>>> print(size_before, got, size_after, others, notes)
0 a 1 ['b'] ['start', 'middle', 'end']
>>> print(shape, sums)
[3, 2, 1, 1, 2, 3] [36, 0]
```

- Item 1: `sum` takes what the two calls of `next` have left, the 7. Then
  the iterator is at its end, and `next` returns its second argument.
- Item 2: `left` and `same` are one iterator, which gives 1, 2, and later
  3. `right` is another iterator over the same list. It has given one
  item, so `list` finds three more.
- Item 3: the loop takes `"a"`, `"b"`, and `"c"` from the iterator and
  ends. The name `mark` keeps its last value, and the other letters are
  still in the iterator.
- Item 4: when the first 2 is removed, the second 2 moves to position 0,
  which the iterator has passed already. The same happens to the second 4.
  The loop never sees these two items, so they stay.
- Item 5: `map` calls `noisy` only when an item is asked for. Before the
  call of `next` the log is empty, and after it the log holds one entry.
- Item 6: each call of `steps` makes a generator with a name `start` of
  its own. The generator for the odd numbers is asked three times, and the
  one for the even numbers once.
- Item 7: the call `stages()` runs nothing. The first `next` runs the body
  to the first `yield`. `list` asks until the generator is finished, so
  the body runs to its end.
- Item 8: `nest(3)` yields 3, then everything that `nest(2)` yields, then
  3 again. A generator expression is a generator: the first `sum` uses it
  up, and the second finds nothing.

</details>

---

## Looking ahead

There is no examination next week. Exam 9, in Week 14, covers this week
and the next one.

A generator computes its items on demand, and it can be read once. Next
week keeps the first property and drops the second. A **stream** is a
linked list whose rest is a promise: a function that computes the rest
when somebody asks for it, and that remembers the answer. With streams the
series without end of this week become values that can be named, passed
on, and read again: the integers, the primes, and even a series that is
defined by itself. **Lazy evaluation** is the subject of Week 13.
