# Week 13 Practice — Lazy Evaluation

17 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_the_first_answer.py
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
| 1 | [The First Answer](#p01-the-first-answer) | Fundamental | 6 | [`p01_the_first_answer.py`](p01_the_first_answer.py) |
| 2 | [A Promise as an Object](#p02-a-promise-as-an-object) | Fundamental | 8 | [`p02_a_promise_as_an_object.py`](p02_a_promise_as_an_object.py) |
| 3 | [As Long As](#p03-as-long-as) | Fundamental | 8 | [`p03_as_long_as.py`](p03_as_long_as.py) |
| 4 | [Apply Again and Again](#p04-apply-again-and-again) | Fundamental | 6 | [`p04_apply_again_and_again.py`](p04_apply_again_and_again.py) |
| 5 | [Fix the Stream of a List](#p05-fix-the-stream-of-a-list) | Fundamental | 8 | [`p05_fix_the_stream_of_a_list.py`](p05_fix_the_stream_of_a_list.py) |
| 6 | [Defined by Itself](#p06-defined-by-itself) | Standard | 12 | [`p06_defined_by_itself.py`](p06_defined_by_itself.py) |
| 7 | [Running Totals](#p07-running-totals) | Standard | 12 | [`p07_running_totals.py`](p07_running_totals.py) |
| 8 | [Two Streams in Turns](#p08-two-streams-in-turns) | Standard | 12 | [`p08_two_streams_in_turns.py`](p08_two_streams_in_turns.py) |
| 9 | [The Digits of a Fraction](#p09-the-digits-of-a-fraction) | Standard | 12 | [`p09_the_digits_of_a_fraction.py`](p09_the_digits_of_a_fraction.py) |
| 10 | [Find and Fix: Every Multiple](#p10-find-and-fix-every-multiple) | Standard | 15 | [`p10_find_and_fix_every_multiple.py`](p10_find_and_fix_every_multiple.py) |
| 11 | [A Stream from an Iterator](#p11-a-stream-from-an-iterator) | Intermediate | 15 | [`p11_a_stream_from_an_iterator.py`](p11_a_stream_from_an_iterator.py) |
| 12 | [Numbers with Small Factors](#p12-numbers-with-small-factors) | Intermediate | 22 | [`p12_numbers_with_small_factors.py`](p12_numbers_with_small_factors.py) |
| 13 | [All the Pairs](#p13-all-the-pairs) | Intermediate | 20 | [`p13_all_the_pairs.py`](p13_all_the_pairs.py) |
| 14 | [Every Word](#p14-every-word) | Intermediate | 22 | [`p14_every_word.py`](p14_every_word.py) |
| 15 | [Two People, One Account](#p15-two-people-one-account) | Intermediate | 25 | [`p15_two_people_one_account.py`](p15_two_people_one_account.py) |
| 16 | [Series without End](#p16-series-without-end) | Challenging | 30 | [`p16_series_without_end.py`](p16_series_without_end.py) |
| 17 | [Two Cubes, Two Ways](#p17-two-cubes-two-ways) | Challenging | 35 | [`p17_two_cubes_two_ways.py`](p17_two_cubes_two_ways.py) |

---

## P01. The First Answer

*Fundamental · about 6 minutes · [`p01_the_first_answer.py`](p01_the_first_answer.py)*

`thunks` is a list of functions without parameters. Each of them looks for
an answer: it returns the answer, or `None` if it has found none.

Write `first_value(thunks, make_default)`. It calls the functions of the
list in order and returns the first result that is not `None`. If no
function of the list has an answer, it returns the value of
`make_default()`; `make_default` is a function without parameters as well.

The function does no more work than it must. It calls no function of the
list after the one that gave the answer, it calls no function twice, and
it calls `make_default` only when the list has given no answer. An answer
may be any value except `None`, also a false one such as `0` or `""`.

```python
def first_value(thunks, make_default):
    """Return the first result of the thunks that is not None, or the value of
    make_default() if there is none.

    >>> first_value([lambda: None, lambda: 7, lambda: 1 / 0], lambda: 0)
    7
    >>> first_value([lambda: None, lambda: None], lambda: "no answer")
    'no answer'
    >>> first_value([lambda: 0, lambda: 5], lambda: 1 / 0)
    0
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. A Promise as an Object

*Fundamental · about 8 minutes · [`p02_a_promise_as_an_object.py`](p02_a_promise_as_an_object.py)*

The lecture built a promise from a function with local state. Write the
same thing as a class.

- `Promise(compute)` takes a function without parameters. It makes the
  promise and calls nothing.
- `p.force()` returns the value of `compute()`. The function is called at
  the first call of `force`. Every later call of `force` returns the same
  value and calls nothing.
- `p.is_ready()` returns `True` if the value has been computed, and
  `False` otherwise. It never computes the value itself.

The value may be anything, also `None` or a false value such as `0`. Every
promise has a value of its own: forcing one promise says nothing about
another.

```python
class Promise:
    """A value that is computed when it is first asked for, and then kept.

    >>> def work():
    ...     print("working")
    ...     return 6 * 7
    >>> p = Promise(work)
    >>> p.is_ready()
    False
    >>> p.force()
    working
    42
    >>> p.force()
    42
    >>> p.is_ready()
    True
    """

    def __init__(self, compute):
        "*** YOUR CODE HERE ***"

    def force(self):
        """Return the value, and compute it first if that has not been done."""
        "*** YOUR CODE HERE ***"

    def is_ready(self):
        """Return True if the value has been computed."""
        "*** YOUR CODE HERE ***"
```

---

## P03. As Long As

*Fundamental · about 8 minutes · [`p03_as_long_as.py`](p03_as_long_as.py)*

Write `take_while(keep, s)`. `s` is a stream, and `keep` is a function of
one argument. The function returns a Python list of the items at the
beginning of `s` for which `keep` is true. The list ends before the first
item `x` for which `keep(x)` is false. What comes after that item is not
looked at, also if `keep` is true for it.

The stream may have no end. Then it has an item for which `keep` is false,
and the function must not compute anything behind that item: it is the
last item of `s` that is asked for. If the stream ends before such an item
comes, the list holds all its items. The list may be several thousand
items long.

The file gives you `integers_from`, to try your function with.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ... (Given.)"""
    return stream(n, lambda: integers_from(n + 1))


def take_while(keep, s):
    """Return the list of the items at the beginning of the stream s for which
    keep is true.

    >>> take_while(lambda x: x < 5, integers_from(1))
    [1, 2, 3, 4]
    >>> take_while(lambda x: x % 2 == 1, integers_from(1))
    [1]
    >>> take_while(lambda x: x > 0, integers_from(-2))
    []
    >>> s = integers_from(10)
    >>> take_while(lambda x: x * x < 150, s)
    [10, 11, 12]
    >>> s
    stream(10, stream(11, stream(12, stream(13, <promise>))))
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. Apply Again and Again

*Fundamental · about 6 minutes · [`p04_apply_again_and_again.py`](p04_apply_again_and_again.py)*

Write `iterate(f, x)`. It returns the stream without end

```text
x,  f(x),  f(f(x)),  f(f(f(x))),  ...
```

Its first item is `x`, and every later item is `f` applied to the item
before it.

Making the stream does not call `f`. Each further item costs one call of
`f`: when `m` items of the stream have been computed, `f` has been called
`m - 1` times.

The file gives you `take`, to look at the beginning of a stream.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def iterate(f, x):
    """Return the stream x, f(x), f(f(x)), ...

    >>> take(iterate(lambda x: 2 * x, 1), 8)
    [1, 2, 4, 8, 16, 32, 64, 128]
    >>> take(iterate(lambda word: word + "!", "hey"), 3)
    ['hey', 'hey!', 'hey!!']
    >>> iterate(lambda x: 1 / 0, 5)
    stream(5, <promise>)
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Stream of a List

*Fundamental · about 8 minutes · [`p05_fix_the_stream_of_a_list.py`](p05_fix_the_stream_of_a_list.py)*

`stream_of(items)` is meant to return the stream of the items of a Python
list, in the order of the list. For an empty list it returns
`empty_stream`.

The function below builds the stream from the back. It starts with the
empty stream and puts one item after the other in front of it. But the
stream that it returns is wrong for almost every list. Try it, and look at
the display of the result. Find the mistake and correct it. Change as
little as you can.

The file gives you `take`, to look at the beginning of a stream.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def stream_of(items):
    """Return the stream of the items of the list items.

    >>> take(stream_of([1, 2, 3]), 5)
    [1, 2, 3]
    >>> s = stream_of(["a", "b"])
    >>> take(s, 5)
    ['a', 'b']
    >>> s
    stream('a', stream('b', empty_stream))
    >>> stream_of([])
    empty_stream
    """
    s = empty_stream
    k = len(items)
    while k > 0:
        k = k - 1
        s = stream(items[k], lambda: s)
    return s
```

---

## P06. Defined by Itself

*Standard · about 12 minutes · [`p06_defined_by_itself.py`](p06_defined_by_itself.py)*

A stream can be described by a rule that its own items follow, as `fibs`
is in the lecture. Write `recurrence(a, b, p, q)`. It returns the stream
without end `x0, x1, x2, ...` in which

- `x0` is `a` and `x1` is `b`,
- every later item is `p` times the item before it plus `q` times the item
  before that one: `x2 = p * x1 + q * x0`, `x3 = p * x2 + q * x1`, and so
  on.

The four arguments are integers. `recurrence(0, 1, 1, 1)` is the stream of
the Fibonacci numbers.

The stream must be *defined by itself*: bind a name to
`stream(a, lambda: ...)`, and let that name stand inside the thunk. The
file gives you `add_streams` and `scale_stream` for this, and `take` to
look at a result. The restrictions below leave no other way: a function
that you write may not call itself, and you may not use a loop.

**Restrictions**

- Do not use recursion; no function may call itself.
- Do not use loops or comprehensions.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def add_streams(s, t):
    """Return the stream of the sums of the items of s and t at the same
    positions. (Given.)"""
    if s is empty_stream or t is empty_stream:
        return empty_stream
    return stream(stream_first(s) + stream_first(t),
                  lambda: add_streams(stream_rest(s), stream_rest(t)))


def scale_stream(s, k):
    """Return the stream of the items of the stream s, each multiplied by k.
    (Given.)"""
    if s is empty_stream:
        return empty_stream
    return stream(stream_first(s) * k, lambda: scale_stream(stream_rest(s), k))


def recurrence(a, b, p, q):
    """Return the stream that begins with a and b, in which every later item
    is p times the item before it plus q times the item before that one.

    >>> take(recurrence(0, 1, 1, 1), 10)
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    >>> take(recurrence(0, 1, 2, 1), 8)
    [0, 1, 2, 5, 12, 29, 70, 169]
    >>> take(recurrence(5, 8, 2, -1), 6)
    [5, 8, 11, 14, 17, 20]
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. Running Totals

*Standard · about 12 minutes · [`p07_running_totals.py`](p07_running_totals.py)*

Write `running(f, s)`. `s` is a stream with the items `x0, x1, x2, ...`,
and `f` is a function of two arguments. The result is the stream

```text
x0,  f(x0, x1),  f(f(x0, x1), x2),  f(f(f(x0, x1), x2), x3),  ...
```

Its first item is the first item of `s`. Every later item is `f` applied
to the item before it *in the result* and to the next item of `s`. With
addition for `f` these are the running totals of `s`, and with `max` each
item is the largest item of `s` so far.

The result has as many items as `s`. It has no end if `s` has none, and it
is `empty_stream` if `s` is. The function looks no further than it is
asked to: when `m` items of the result have been computed, `m` items of
`s` have been computed, and `f` has been called `m - 1` times.

The file gives you `take` and `integers_from`.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ... (Given.)"""
    return stream(n, lambda: integers_from(n + 1))


def running(f, s):
    """Return the stream of the running results of f over the stream s.

    >>> take(running(lambda total, x: total + x, integers_from(1)), 6)
    [1, 3, 6, 10, 15, 21]
    >>> take(running(lambda number, digit: 10 * number + digit, integers_from(1)), 5)
    [1, 12, 123, 1234, 12345]
    >>> short = stream(3, lambda: stream(1, lambda: stream(4, lambda: empty_stream)))
    >>> take(running(max, short), 9)
    [3, 3, 4]
    >>> running(max, empty_stream)
    empty_stream
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Two Streams in Turns

*Standard · about 12 minutes · [`p08_two_streams_in_turns.py`](p08_two_streams_in_turns.py)*

`stream_append` of the lecture never reaches its second stream when the
first one has no end. Write `interleave(s, t)`, which is fair to both. Its
result begins with the first item of `s`. Then comes the first item of
`t`, then the second item of `s`, the second item of `t`, and so on. When
one of the two streams ends, the result goes on with the items that are
left in the other one. Each of the two may have no end, and each may be
`empty_stream`.

The function looks no further than it is asked to. When `m` items of the
result have been computed, `s` and `t` together have computed no more than
`m + 1` items.

The file gives you `take` and `integers_from`.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ... (Given.)"""
    return stream(n, lambda: integers_from(n + 1))


def interleave(s, t):
    """Return the stream of the items of s and t in turns, and then of what is
    left of the longer one.

    >>> take(interleave(integers_from(1), integers_from(100)), 7)
    [1, 100, 2, 101, 3, 102, 4]
    >>> short = stream("a", lambda: stream("b", lambda: empty_stream))
    >>> take(interleave(short, integers_from(1)), 7)
    ['a', 1, 'b', 2, 3, 4, 5]
    >>> take(interleave(integers_from(1), short), 6)
    [1, 'a', 2, 'b', 3, 4]
    """
    "*** YOUR CODE HERE ***"
```

---

## P09. The Digits of a Fraction

*Standard · about 12 minutes · [`p09_the_digits_of_a_fraction.py`](p09_the_digits_of_a_fraction.py)*

Long division gives the digits of a fraction one at a time, for as long as
somebody wants more. Write `digits(num, den, base)`. `num` and `den` are
integers with `0 <= num < den`, and `base` is an integer from 2 on. The
result is the stream of the digits that stand behind the point when the
fraction `num / den` is written in that base. `digits(1, 7, 10)` is the
stream 1, 4, 2, 8, 5, 7, 1, 4, 2, ..., because 1/7 is 0.142857142...

A digit is an integer from 0 to `base - 1`. If the division comes out
even, the stream ends with the last digit that is not zero:
`digits(3, 8, 10)` has the three items 3, 7, 5, because 3/8 is 0.375, and
`digits(0, 5, 10)` is `empty_stream`. Otherwise the stream has no end.

One step of long division goes like this. Multiply what is left of the
numerator by the base. The quotient of that product and `den` is the next
digit, and the remainder is what is left for the next step. Do not compute
with numbers that have a point: they hold about sixteen digits, and the
stream must be right at every position.

The file gives you `take`, to look at the beginning of a stream.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def digits(num, den, base):
    """Return the stream of the digits behind the point of num / den, written
    in the given base.

    >>> take(digits(1, 7, 10), 9)
    [1, 4, 2, 8, 5, 7, 1, 4, 2]
    >>> take(digits(3, 8, 10), 9)
    [3, 7, 5]
    >>> take(digits(1, 3, 2), 6)
    [0, 1, 0, 1, 0, 1]
    >>> digits(0, 5, 10)
    empty_stream
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: Every Multiple

*Standard · about 15 minutes · [`p10_find_and_fix_every_multiple.py`](p10_find_and_fix_every_multiple.py)*

`multiples_from(a, d)` is supposed to return the stream, in increasing
order, of the multiples of `d` that are not smaller than `a`. `a` and `d`
are integers with `0 <= a <= 100000` and `1 <= d <= 100000`. The function
looks at the integers from `a` on, one at a time:

```python
def multiples_from(a, d):
    if a % d == 0:
        return stream(a, lambda: multiples_from(a + 1, d))
    return multiples_from(a + 1, d)
```

The function describes the right stream, and for many arguments it also
returns it. For others, Python stops it with an error. Do two things.

1. Bind the name `counterexample` to a list `[a, d]` of two integers in
   the ranges above for which the first three items of
   `multiples_from(a, d)` cannot be computed. The hidden test runs the
   function with your two numbers. Choose them so that it fails clearly:
   an error that hangs on the last few steps may not appear on another
   computer.
2. Write `fixed_multiples_from(a, d)`, which returns the right stream for
   all `a` and `d` in the ranges above. As a function on streams should,
   it computes the first item when it is called and every further item
   when that item is asked for.

The file gives you `take`, to look at the beginning of a stream.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


counterexample = [10, 4]


def fixed_multiples_from(a, d):
    """Return the stream of the multiples of d that are not smaller than a.

    >>> take(fixed_multiples_from(10, 4), 5)
    [12, 16, 20, 24, 28]
    >>> take(fixed_multiples_from(0, 3), 4)
    [0, 3, 6, 9]
    >>> take(fixed_multiples_from(1, 50000), 3)
    [50000, 100000, 150000]
    >>> fixed_multiples_from(7, 5)
    stream(10, <promise>)
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. A Stream from an Iterator

*Intermediate · about 15 minutes · [`p11_a_stream_from_an_iterator.py`](p11_a_stream_from_an_iterator.py)*

A generator can be read once. A stream keeps what it has computed, so it
can be read again. Write `as_stream(iterable)`, which gives a series of
the first kind the memory of the second. It returns the stream of the
items of the iterable, in order. The iterable may be a list, a string, a
range, or an iterator such as a generator, also one without end. If it has
no items, the result is `empty_stream`. An item may be any value, also
`None`.

The stream takes an item from the iterable only when the item is needed,
and it takes every item once. When `m` items of the stream have been
computed, `m` items have been taken from the iterable, however often the
stream has been read.

The file gives you `take`, to look at the beginning of a stream.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def as_stream(iterable):
    """Return the stream of the items of the iterable.

    >>> def loud(items):
    ...     for x in items:
    ...         print("taking", x)
    ...         yield x
    >>> s = as_stream(loud("abc"))
    taking a
    >>> take(s, 2)
    taking b
    ['a', 'b']
    >>> take(s, 2)
    ['a', 'b']
    >>> take(s, 5)
    taking c
    ['a', 'b', 'c']
    >>> take(as_stream(range(10, 20)), 3)
    [10, 11, 12]
    >>> as_stream([])
    empty_stream
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. Numbers with Small Factors

*Intermediate · about 22 minutes · [`p12_numbers_with_small_factors.py`](p12_numbers_with_small_factors.py)*

Write two functions.

`merge(s, t)` takes two streams of numbers. Each of them is in increasing
order and has no number twice, and each may have an end or not. The result
is the stream of all the numbers of both, in increasing order and again
without a number twice: a number that stands in both streams stands once
in the result. The function looks no further than it must. When `m` items
of the result have been computed, `s` and `t` together have computed at
most one item that is not among them.

`smooth(factors)` takes a list of one or more different integers, each of
them 2 or larger. It returns the stream, in increasing order, of all the
positive integers that are a product of numbers of the list. A number of
the list may be used in a product as often as you like, or not at all, so
the first item is 1, the product of no numbers. `smooth([2, 3, 5])` begins
with 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16. The numbers 7, 11, 13, and 14
are missing, because they have a factor that is not in the list.

A test of every integer in turn is too slow, because these numbers soon
lie far apart. Describe the stream by itself instead: it begins with 1,
and when `x` is in the stream, then so is `x` times each number of the
list.

The file gives you `take`, `integers_from`, and `scale_stream`.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ... (Given.)"""
    return stream(n, lambda: integers_from(n + 1))


def scale_stream(s, k):
    """Return the stream of the items of the stream s, each multiplied by k.
    (Given.)"""
    if s is empty_stream:
        return empty_stream
    return stream(stream_first(s) * k, lambda: scale_stream(stream_rest(s), k))


def merge(s, t):
    """Return the stream of the numbers of the increasing streams s and t, in
    increasing order, each number once.

    >>> twos = scale_stream(integers_from(1), 2)
    >>> threes = scale_stream(integers_from(1), 3)
    >>> take(merge(twos, threes), 8)
    [2, 3, 4, 6, 8, 9, 10, 12]
    >>> short = stream(5, lambda: stream(7, lambda: empty_stream))
    >>> take(merge(short, twos), 7)
    [2, 4, 5, 6, 7, 8, 10]
    """
    "*** YOUR CODE HERE ***"


def smooth(factors):
    """Return the stream of the positive integers that are products of numbers
    of the list factors, in increasing order.

    >>> take(smooth([2, 3, 5]), 12)
    [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16]
    >>> take(smooth([2]), 8)
    [1, 2, 4, 8, 16, 32, 64, 128]
    >>> take(smooth([3, 7]), 8)
    [1, 3, 7, 9, 21, 27, 49, 63]
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. All the Pairs

*Intermediate · about 20 minutes · [`p13_all_the_pairs.py`](p13_all_the_pairs.py)*

`s` and `t` are two streams without end, with the items `s0, s1, s2, ...`
and `t0, t1, t2, ...`. Write `pairs(s, t)`. It returns the stream of the
tuples `(si, tj)` for all the positions with `i <= j`. Every such pair
stands somewhere in the stream, at a position that can be reached. The
order is this one: the pairs are sorted by `j`, and pairs with the same
`j` are sorted by `i`.

```text
(s0, t0),
(s0, t1), (s1, t1),
(s0, t2), (s1, t2), (s2, t2),
(s0, t3), (s1, t3), ...
```

The function looks no further than it must. When the last pair that has
been computed is one with `tj`, then no item behind `tj` has been computed
in `t`, and no item behind `sj` in `s`.

Two loops, one inside the other, would print these pairs. A stream cannot
loop without end. What the loops keep in their variables, your function
has to hand on in the arguments of a delayed call.

The file gives you `take` and `integers_from`.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ... (Given.)"""
    return stream(n, lambda: integers_from(n + 1))


def pairs(s, t):
    """Return the stream of the tuples (si, tj) with i <= j, sorted by j and
    then by i.

    >>> take(pairs(integers_from(0), integers_from(0)), 7)
    [(0, 0), (0, 1), (1, 1), (0, 2), (1, 2), (2, 2), (0, 3)]
    >>> take(pairs(integers_from(1), integers_from(10)), 5)
    [(1, 10), (1, 11), (2, 11), (1, 12), (2, 12)]
    >>> s = integers_from(1)
    >>> take(pairs(s, s), 4)
    [(1, 1), (1, 2), (2, 2), (1, 3)]
    >>> s
    stream(1, stream(2, stream(3, <promise>)))
    """
    "*** YOUR CODE HERE ***"
```

---

## P14. Every Word

*Intermediate · about 22 minutes · [`p14_every_word.py`](p14_every_word.py)*

`letters` is a string of one or more different characters: an alphabet.
Write `words(letters)`. It returns the stream of *all* the strings that
can be made of these characters. Shorter strings come first, so the stream
begins with the empty string. Strings of the same length stand in the
order of a dictionary whose alphabet is `letters`, read from left to
right. For `"ab"` the stream is

```text
"", "a", "b", "aa", "ab", "ba", "bb", "aaa", "aab", ...
```

Every string has a position in this stream, and the stream has no end. The
hidden tests read tens of thousands of words, so a word must not cost much
more work than the word before it.

One way to describe the stream is by itself: every word, with one more
character at its end, is a word that comes later.

The file gives you `take`, to look at the beginning of a stream.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def words(letters):
    """Return the stream of all the strings of the characters of letters, the
    shorter ones first.

    >>> take(words("ab"), 9)
    ['', 'a', 'b', 'aa', 'ab', 'ba', 'bb', 'aaa', 'aab']
    >>> take(words("x"), 4)
    ['', 'x', 'xx', 'xxx']
    >>> take(words("01-"), 6)
    ['', '0', '1', '-', '00', '01']
    """
    "*** YOUR CODE HERE ***"
```

---

## P15. Two People, One Account

*Intermediate · about 25 minutes · [`p15_two_people_one_account.py`](p15_two_people_one_account.py)*

Two people share a bank account, and each of them does something with it.
What a person does is not one step. A withdrawal reads the balance, and
later it writes the new balance, and a step of the other person may come
in between. The lecture found six orders for the steps of two
withdrawals, and only two of them ended with the right balance. Write the
program that tries every order, for any two activities.

An activity is given as a function that takes an account and returns the
steps of the activity on that account: a list of functions without
parameters. The steps of one activity are called in the order of the
list, and each step is called once. Making the steps changes nothing. The
account changes only when a step is called. The class `Account` and the
function `withdrawal` of the lecture are given.

- `orders(m, n)` returns the list of all strings that consist of `m`
  letters `"a"` and `n` letters `"b"`, in alphabetical order. Such a
  string is one order for the steps of two activities with `m` and with
  `n` steps: each `"a"` stands for the next step of the first activity,
  and each `"b"` for the next step of the second.
- `run(order, a_steps, b_steps)` calls the steps of the two lists in the
  order that the string `order` gives. It returns `None`.
- `outcomes(start, make_a, make_b)` tries every order of the steps of two
  activities. For each order it makes a new account with the balance
  `start`, gets the steps of both activities for this account with
  `make_a(account)` and `make_b(account)`, and runs them in that order.
  It returns a dictionary. Its keys are the balances that the account can
  have at the end, and the value of a key is the number of orders that
  end with this balance.

An activity has the same number of steps for every account. It may have
no steps at all, or more than two.

**Restrictions**

- Do not import anything.

```python
class Account:
    """A bank account: an object with a balance that changes."""

    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        self.balance = self.balance - amount
        return self.balance


def withdrawal(account, amount):
    """Return the two steps of a withdrawal as a list of two functions
    without parameters. The first reads the balance of the account, and
    the second writes the new balance."""
    seen = 0

    def read():
        nonlocal seen
        seen = account.balance

    def write():
        account.balance = seen - amount

    return [read, write]


def orders(m, n):
    """Return the list of all strings of m letters "a" and n letters "b", in
    alphabetical order.

    >>> orders(1, 2)
    ['abb', 'bab', 'bba']
    >>> orders(2, 2)
    ['aabb', 'abab', 'abba', 'baab', 'baba', 'bbaa']
    >>> orders(0, 0)
    ['']
    """
    "*** YOUR CODE HERE ***"


def run(order, a_steps, b_steps):
    """Call the steps of the lists a_steps and b_steps in the order that the
    string order gives: each "a" calls the next step of a_steps, and each
    "b" the next step of b_steps.

    >>> account = Account(100)
    >>> run("abab", withdrawal(account, 10), withdrawal(account, 25))
    >>> account.balance
    75
    >>> account = Account(100)
    >>> run("bbaa", withdrawal(account, 10), withdrawal(account, 25))
    >>> account.balance
    65
    """
    "*** YOUR CODE HERE ***"


def outcomes(start, make_a, make_b):
    """Return a dictionary of the balances that an account with the balance
    start can have after the two activities, with the number of orders of
    their steps that end with each balance.

    >>> def peter(account):
    ...     return withdrawal(account, 10)
    >>> def paul(account):
    ...     return withdrawal(account, 25)
    >>> outcomes(100, peter, paul) == {65: 2, 75: 2, 90: 2}
    True
    >>> outcomes(100, peter, peter) == {80: 2, 90: 4}
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P16. Series without End

*Challenging · about 30 minutes · [`p16_series_without_end.py`](p16_series_without_end.py)*

A stream of numbers `a0, a1, a2, ...` without end can stand for a *power
series*, which is a polynomial that does not stop:

```text
a0 + a1*x + a2*x^2 + a3*x^3 + ...
```

The numbers are its coefficients. Two series are added coefficient by
coefficient, and that is `add_streams`. Write the two functions that
multiply and divide.

`mul_series(s, t)` returns the series that is the product of the series
`s` and `t`. As with polynomials, its coefficient at position `n` is the
sum of all the products of a coefficient of `s` at a position `i` and a
coefficient of `t` at a position `j` with `i + j = n`.

`invert_series(s)` returns the series `r` for which the product of `s` and
`r` is the series 1, 0, 0, 0, ... The first coefficient of `s` is 1.

Both functions must be lazy enough to stand in the definition of a stream
by itself. When `m` coefficients of a result have been computed, no more
than `m` coefficients of an argument have been computed. The hidden tests
ask for 60 coefficients at most.

The file gives you `take`, `add_streams`, and `scale_stream`. A way to
find the two definitions: write `s` as its first coefficient plus `x`
times the series of the rest of `s`, and multiply out.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def add_streams(s, t):
    """Return the stream of the sums of the items of s and t at the same
    positions. (Given.)"""
    if s is empty_stream or t is empty_stream:
        return empty_stream
    return stream(stream_first(s) + stream_first(t),
                  lambda: add_streams(stream_rest(s), stream_rest(t)))


def scale_stream(s, k):
    """Return the stream of the items of the stream s, each multiplied by k.
    (Given.)"""
    if s is empty_stream:
        return empty_stream
    return stream(stream_first(s) * k, lambda: scale_stream(stream_rest(s), k))


def mul_series(s, t):
    """Return the product of the series s and t.

    >>> ones = stream(1, lambda: ones)
    >>> take(mul_series(ones, ones), 6)
    [1, 2, 3, 4, 5, 6]
    >>> catalan = stream(1, lambda: mul_series(catalan, catalan))
    >>> take(catalan, 8)
    [1, 1, 2, 5, 14, 42, 132, 429]
    """
    "*** YOUR CODE HERE ***"


def invert_series(s):
    """Return the series whose product with the series s is 1, 0, 0, ... The
    first coefficient of s is 1.

    >>> zeros = stream(0, lambda: zeros)
    >>> one_minus_x = stream(1, lambda: stream(-1, lambda: zeros))
    >>> take(invert_series(one_minus_x), 5)
    [1, 1, 1, 1, 1]
    >>> ones = stream(1, lambda: ones)
    >>> take(invert_series(ones), 5)
    [1, -1, 0, 0, 0]
    """
    "*** YOUR CODE HERE ***"
```

---

## P17. Two Cubes, Two Ways

*Challenging · about 35 minutes · [`p17_two_cubes_two_ways.py`](p17_two_cubes_two_ways.py)*

1729 is the smallest number that is the sum of two positive cubes in two
different ways: it is 1 + 1728, and it is 729 + 1000. This problem finds
all such numbers with a stream of pairs that is sorted by a weight, and
the same function finds the sums of two squares in two ways. Write two
functions.

`pairs_by(weight)` returns the stream of all the tuples `(i, j)` of
integers with `1 <= i <= j`, in the order of their weights
`weight(i, j)`, the smallest weight first. `weight` is a function of two
arguments that returns a number, and it is larger for a larger `i` and
larger for a larger `j`. Of two pairs of the same weight, the pair with
the smaller `i` comes first. Every pair stands somewhere in the stream,
and the function calls `weight` only for pairs that it must compare: it
looks at no row of pairs before a pair of that row can be the next.

`two_ways(weight)` returns the stream, in increasing order, of the weights
that two or more different pairs have. Each of these weights stands once,
also when three pairs have it. In the stream of `pairs_by(weight)`, pairs
of the same weight stand next to each other, and that is where these
weights show. `two_ways` reads that stream only as far as it must for the
weights that are asked for: the hidden tests count the calls of `weight`,
and a table of all the pairs up to some bound makes too many. The numbers
of the title are `two_ways(lambda i, j: i ** 3 + j ** 3)`.

A start for `pairs_by`: the pairs with `i = 1` are one stream, in the
order of `j`. So are the pairs with `i = 2`, and so on. The smallest pair
of all is the first one of the first of these streams. The hidden tests
ask for the first 25 numbers of the title at most.

The file gives you `take`, to look at the beginning of a stream.

```python
from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def pairs_by(weight):
    """Return the stream of the tuples (i, j) with 1 <= i <= j, in the order
    of their weights.

    >>> take(pairs_by(lambda i, j: i + j), 9)
    [(1, 1), (1, 2), (1, 3), (2, 2), (1, 4), (2, 3), (1, 5), (2, 4), (3, 3)]
    >>> take(pairs_by(lambda i, j: i ** 3 + j ** 3), 6)
    [(1, 1), (1, 2), (2, 2), (1, 3), (2, 3), (3, 3)]
    """
    "*** YOUR CODE HERE ***"


def two_ways(weight):
    """Return the stream of the weights that two or more pairs have, in
    increasing order.

    >>> take(two_ways(lambda i, j: i ** 3 + j ** 3), 3)
    [1729, 4104, 13832]
    >>> take(two_ways(lambda i, j: i * i + j * j), 6)
    [50, 65, 85, 125, 130, 145]
    """
    "*** YOUR CODE HERE ***"
```
