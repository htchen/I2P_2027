# Week 13 Lecture Notes — Lazy Evaluation

> Part V · Programs as Data · Reading: *SICP* 3.5.1–3.5.3, 3.5.5, and
> 3.4.1; *Composing Programs*, second edition, 4.2.10

---

## Student route

- **Core:** delay an expression with a function without parameters, and
  say when it is evaluated; write a function that takes delayed
  expressions and decides which of them to evaluate; write a promise,
  which computes its value once; build a stream from a first item and a
  promised rest; write functions that take, map, and filter streams and do
  no more work than is asked for; define a stream without end, also one
  that is defined by itself; say what an object with state and a stream
  of states each do with time, and find the orders in which the steps of
  two activities on a shared object can happen.
- **Practice:** work through the [Week 13 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–15 are Intermediate, like Problem 3; and
  problems 16–17 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–17 when you can. Problems 18 to 20 do not
  ask for a function from a specification. In problem 18 you write the tests
  that tell a right function from wrong ones (Standard). In problem 19 you
  read new versions of a function and find those that do not do what the old
  one does (Standard). In problem 20 you read a program of sixty lines or
  more and add one function to it (Intermediate). The
  [examples](../examples/) are complete programs that you can run and
  change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions:
  [No Repeats in a Row](../../week07/practice/README.md#p06-no-repeats-in-a-row)
  (Week 7, problem 6: building a linked list by recursion) and
  [An Accumulator](../../week10/practice/README.md#p01-an-accumulator)
  (Week 10, problem 1: a function that keeps a value between its calls). On
  the website, **Start over** gives the empty starter back.
- **Supporting ideas:** the sieve of Eratosthenes, the stream of the
  approximations of a square root, and the comparison of lists,
  generators, and streams are good to have seen. The idea behind them
  matters more: a program can decide *when* an expression is evaluated,
  and a value can stand for a computation that has not been done yet.
- **Lisp connection:** boxes marked *Lisp connection* show the Scheme of
  SICP section 3.5, where streams come from, and what SICP says about
  time. The boxes are not examined.

**Examinations.** There is no examination this week. Exam 9, in Week 14,
covers Weeks 12 and 13: iterators and generators, and the material of this
lecture.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Delay an expression with a function without parameters (a thunk), and
   say when the expression is evaluated and which values its names have
   then.
2. Write a function that takes thunks and decides which of them to call,
   and explain why a function cannot do this with ordinary arguments.
3. Write a promise: a function that computes a value at its first call and
   returns the same value from then on.
4. Build a stream from a first item and a promised rest, with `stream`,
   `stream_first`, and `stream_rest`, and predict how much of a stream has
   been computed after a series of calls.
5. Write functions on streams that do no more work than is asked for:
   take some items, map, filter, and combine two streams.
6. Define a stream without end, also one that is defined by itself,
   explain how its items are computed, and choose between a list, a
   generator, and a stream.
7. Describe something that changes as a stream of its states, compare the
   stream with an object that has state, and find the orders in which the
   steps of two activities on a shared object can happen.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | When is an expression evaluated? | Delay expressions with thunks, write a function that chooses what to evaluate, and write a promise |
| 2 | How can a list be computed only as far as it is needed? | Build streams, and write functions that take, map, and filter them |
| 3 | What can a stream without end describe? | Define the integers, the Fibonacci numbers, and the primes as streams, and a square root as a stream of approximations; compare an account as an object with an account as a stream |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Delayed evaluation

### 1. When is an expression evaluated?

Week 1 gave the rule for a call expression: evaluate the operator and the
operands, then apply the function to the arguments. It also gave the rule
a name, **applicative order**, and Week 2 showed what follows from it. A
function receives the values of all its operands, whether it needs them or
not.

```python
def loud(x):
    print("evaluating", x)
    return x

def if_function(condition, true_result, false_result):
    """Return true_result if condition is true, and false_result otherwise."""
    if condition:
        return true_result
    else:
        return false_result
```

```python
>>> if_function(True, loud(1), loud(2))
evaluating 1
evaluating 2
1
```

Both results were computed, and one of them was thrown away. In Week 2 this
was the reason why `if` cannot be a function: the call
`if_function(x != 0, 1 / x, 0)` divides by zero before the body of
`if_function` begins. The `if` statement, the conditional expression, and
the operators `and` and `or` are *special forms*. Each has a rule of its
own, which says which of its parts are evaluated.

Last week showed a second way to hold a computation back. The body of a
generator function does not run when the function is called. It runs piece
by piece, each time somebody asks for the next item.

This week is about the question behind both: **when** is an expression
evaluated? So far Python has answered it for us. Now we take the answer
into our own hands. The tool for it is small, and we have had it since
Week 5.

### 2. Thunks

```python
>>> later = lambda: loud(3) * 2
>>> later()
evaluating 3
6
>>> later()
evaluating 3
6
```

The first line displays nothing. A `lambda` expression makes a function,
and the body of a function is not evaluated when the function is made. It
is evaluated when the function is called, and again at every later call.

A function without parameters that is made to delay an expression is
called a **thunk**. To delay an expression, write `lambda:` in front of it.
To get its value, call the thunk.

Three facts about thunks carry the rest of this lecture.

**Nothing happens before the call.** A thunk is a value like any other. It
can be bound to a name, passed to a function, or put into a list, and its
expression waits. An expression that would be an error does no harm as long
as nobody calls its thunk:

```python
>>> trouble = lambda: 1 / 0
>>> plan = [lambda: loud(1), trouble, lambda: loud(3)]
>>> plan[2]()
evaluating 3
3
```

**Every call evaluates again.** A thunk keeps an expression, not a value.
Two calls of `later` above did the work twice.

**A name is looked up when the body runs.** This is the rule of Week 5 for
every function: the body is evaluated in a new frame, and a name that the
frame does not bind is looked up in the frame in which the function was
created. What counts is the value that the name has at the time of the
call:

```python
>>> x = 3
>>> twice_x = lambda: loud(x) * 2
>>> x = 5
>>> twice_x()
evaluating 5
10
```

The thunk does not hold the number 6. It holds the expression
`loud(x) * 2` and the place where `x` is to be looked up.

<!-- figure: trace
function: loud
program:
    x = 3
    twice_x = lambda: loud(x) * 2
    x = 5
    a = twice_x()
    b = twice_x()
run: print(a, b)
-->

A thunk that is made inside a function keeps the frame of that call, as
every function that is created in a function does:

```python
def power_later(base, exponent):
    """Return a thunk for base ** exponent."""
    return lambda: loud(base) ** exponent
```

```python
>>> cube_of_two = power_later(2, 3)
>>> cube_of_two()
evaluating 2
8
```

The third fact sets a trap when thunks are made in a loop:

```python
>>> thunks = []
>>> for k in range(3):
...     thunks.append(lambda: k * k)
>>> [t() for t in thunks]
[4, 4, 4]
```

The list holds three thunks, but there is one name `k`. When the thunks are
called, the loop is over and `k` is 2. If each thunk is made by a call of
a function, each has a frame of its own, with a `k` of its own that never
changes:

```python
def square_later(k):
    return lambda: k * k
```

```python
>>> thunks = [square_later(k) for k in range(3)]
>>> [t() for t in thunks]
[0, 1, 4]
```

#### Try it now [Core live] — now or later? (4 minutes)

With `loud` as above, predict everything that these lines display.

```text
>>> n = 2
>>> twice_n = lambda: loud(n) + loud(n)
>>> n = 4
>>> twice_n()
>>> answers = [loud(1), lambda: loud(2), loud(3)]
>>> answers[1]() + answers[0]
```

<details>
<summary>Reveal solution</summary>

```python
>>> n = 2
>>> twice_n = lambda: loud(n) + loud(n)
>>> n = 4
>>> twice_n()
evaluating 4
evaluating 4
8
>>> answers = [loud(1), lambda: loud(2), loud(3)]
evaluating 1
evaluating 3
>>> answers[1]() + answers[0]
evaluating 2
3
```

The line that makes `twice_n` evaluates nothing. When the thunk is called,
`n` is 4, and the body evaluates `loud(n)` twice. The list display
evaluates its first and its third item at once; the second item is a
thunk, which waits until the last line calls it.

</details>

### 3. A function that chooses what to evaluate

With thunks a function can do what `if_function` could not. The caller
delays the two results, and the function calls one of the thunks:

```python
def lazy_if(condition, if_true, if_false):
    """Return the value of if_true() if condition is true, and otherwise
    the value of if_false()."""
    if condition:
        return if_true()
    else:
        return if_false()
```

```python
>>> lazy_if(True, lambda: loud(1), lambda: loud(2))
evaluating 1
1
```

The function that failed in Week 2 works now, and so does a recursive
function:

```python
def reciprocal(x):
    """Return 1 / x, or 0 if x is 0."""
    return lazy_if(x != 0, lambda: 1 / x, lambda: 0)

def factorial(n):
    return lazy_if(n == 0, lambda: 1, lambda: n * factorial(n - 1))
```

```python
>>> reciprocal(4)
0.25
>>> reciprocal(0)
0
>>> factorial(5)
120
```

With `if_function`, the call `factorial(5)` would never end: the operand
`n * factorial(n - 1)` is evaluated before `if_function` can look at the
condition, also when `n` is 0. With `lazy_if`, the operand is a thunk, and
making a thunk evaluates nothing. In the tree of calls below, every call of
`lazy_if` calls exactly one of its two thunks.

<!-- figure: trace
view: tree
function: lazy_if
function: factorial
run: print(factorial(2))
-->

So the difference between a function and a special form is a difference in
*who writes the lambda*. The statement `if` delays its two branches by
itself. A function can do the same when the caller delays the operands by
hand. An evaluator that delayed every operand of every call, and evaluated
an operand only when its value was needed, would follow the **normal
order** of Week 2. Python does not, and neither does Scheme. Thunks give
us that order in the places where we ask for it.

Delayed operands are also of practical use. In Week 10, `d.get(key,
default)` returned a default for a missing key. The default is an operand,
so it is always evaluated:

```python
>>> ages = {"Ada": 36}
>>> ages.get("Ada", loud(0))
evaluating 0
36
```

If the default takes long to compute, that is a waste. A function that
takes a thunk computes the default only when it is needed:

```python
def lookup(table, key, make_default):
    """Return table[key]. If the key is missing, store make_default() under
    the key first."""
    if key not in table:
        table[key] = make_default()
    return table[key]
```

```python
>>> lookup(ages, "Ada", lambda: loud(0))
36
>>> lookup(ages, "Bob", lambda: loud(0))
evaluating 0
0
>>> ages
{'Ada': 36, 'Bob': 0}
```

#### Try it now [Core live] — `or` as a function (5 minutes)

The operator `or` evaluates its right operand only if the left one is
false. Write a function `either(a, b)` that does the same with two thunks:
it returns the value of `a()` if that value is true, and otherwise the
value of `b()`. It calls `b` only when it must, and it calls `a` once.

<details>
<summary>Reveal solution</summary>

```python
def either(a, b):
    """Return the value of a() if it is true, and otherwise the value of b().

    >>> either(lambda: 0, lambda: 5)
    5
    >>> either(lambda: 3, lambda: 1 / 0)
    3
    """
    value = a()
    if value:
        return value
    return b()
```

```python
>>> either(lambda: loud(3), lambda: loud(4))
evaluating 3
3
>>> either(lambda: loud(0), lambda: loud("none"))
evaluating 0
evaluating none
'none'
```

The value of `a()` is kept in a name. A body such as
`return a() if a() else b()` calls `a` twice, and the second call does the
work again.

</details>

### 4. Promises: compute once

A thunk does its work at every call. That is wasteful when the work is
long and the value does not change. What we want is a thunk that works at
its first call and remembers the value. Such a function has state, and
Week 10 showed how to give a function state of its own:

```python
def make_promise(compute):
    """Return a function without parameters. Its first call returns
    compute(), and every later call returns that same value."""
    done = False
    value = None

    def force():
        nonlocal done, value
        if not done:
            value = compute()
            done = True
        return value

    return force
```

```python
>>> p = make_promise(lambda: loud(6) * 7)
>>> p()
evaluating 6
42
>>> p()
42
>>> p() + p()
84
```

The function that `make_promise` returns is called a **promise**: a value
that stands for the result of a computation which is done when the result
is first asked for. Asking is called *forcing* the promise. Nothing is
computed when the promise is made, and nothing is computed twice.

<!-- figure: trace
function: loud
function: make_promise
program:
    p = make_promise(lambda: loud(6) * 7)
    a = p()
    b = p()
run: print(a, b)
-->

The frame of `make_promise` lives on, because `force` was created in it. It
holds the three names that `force` needs: the thunk `compute`, the flag
`done`, and the `value`.

Why a flag, when `value` could start as `None` and the test could be
`if value is None`? Because `None` may be the value. A promise for the
result of `print("hello")` would then print at every call. The same holds
for `if not value`, which fails for 0, for `""`, and for an empty list. A
value says nothing about whether it has been computed.

A promise is a relative of the function `memo` of Week 10. `memo(f)`
remembers one value for every argument that `f` has been called with, in a
dictionary. A promise remembers the one value of a function that has no
arguments.

A thunk and a promise answer the same call, with `()`, so a function such
as `lazy_if` or `lookup` takes either. The difference shows only when the
call comes a second time.

> **Lisp connection.** Scheme has both tools in its language. The special
> form `delay` makes a promise for an expression, and `force` asks for the
> value:
>
> ```scheme
> (define p (delay (* 6 7)))
> (force p)                       ; 42
> ```
>
> `delay` must be a special form, because its operand is not evaluated.
> SICP section 3.5.1 explains it as a `lambda` with a memory, the same
> function with local state that we have just written:
>
> ```scheme
> (define (memo-proc proc)
>   (let ((already-run? false) (result false))
>     (lambda ()
>       (if (not already-run?)
>           (begin (set! result (proc))
>                  (set! already-run? true)
>                  result)
>           result))))
> ```
>
> `(delay <expression>)` then means
> `(memo-proc (lambda () <expression>))`, and `(force p)` means `(p)`. In
> Python we write the `lambda:` ourselves, because we cannot add a special
> form to the language. In Weeks 14 and 15 we write an evaluator, and
> there we can.

#### Try it now [Core live] — a promise for a sum (5 minutes)

Write `later_sum(p, q)`. Its arguments are two promises for numbers, and it
returns a promise for their sum. Making the promise forces nothing. The
first call of the result forces `p` and `q`, and no call computes anything
twice.

<details>
<summary>Reveal solution</summary>

```python
def later_sum(p, q):
    """Return a promise for the sum of the values of the promises p and q.

    >>> p = make_promise(lambda: loud(1))
    >>> q = make_promise(lambda: loud(2))
    >>> total = later_sum(p, q)
    >>> total()
    evaluating 1
    evaluating 2
    3
    >>> total()
    3
    >>> p()
    1
    """
    return make_promise(lambda: p() + q())
```

The expression `p() + q()` is delayed by the `lambda:`, and `make_promise`
gives it a memory. A promise can be built from other promises, and still
nothing is computed before somebody asks. The next hour builds a whole data
structure in this way.

</details>

---

## Hour 2 — Streams

### 5. A list with a promised rest

A linked list of Week 7 is `nil`, or a pair of a first item and a rest,
where the rest is a linked list again. All its pairs exist at once.
`integers(1, 1000000)` builds a million pairs before anybody has looked at
the second one.

Change one word of that definition. Let the rest be a *promise* of a list:

```python
from sicp import pair, first, rest, nil

empty_stream = nil

def stream(a, compute_rest):
    """Return the stream whose first item is a. Its rest is the value of
    compute_rest(), which is computed when the rest is first asked for."""
    return pair(a, make_promise(compute_rest))

def stream_first(s):
    """Return the first item of the stream s."""
    return first(s)

def stream_rest(s):
    """Return the rest of the stream s, which is a stream again."""
    return rest(s)()
```

A **stream** is the empty stream, or a pair of a first item and a promise
for the rest, where the rest is a stream again. The constructor takes the
first item as a value and the rest as a thunk. The selector `stream_rest`
forces the promise, so the rest is computed when somebody asks for it for
the first time, and never again.

```python
def integers_from(n):
    """Return the stream of the integers n, n + 1, n + 2, ..."""
    return stream(n, lambda: integers_from(n + 1))
```

```python
>>> s = integers_from(1)
>>> stream_first(s)
1
>>> stream_first(stream_rest(s))
2
>>> stream_first(stream_rest(stream_rest(s)))
3
```

`integers_from` calls itself, and it has no base case. Why does the call
`integers_from(1)` return at all? Because the call of itself stands in the
body of a `lambda` expression, and that body is not evaluated when the
stream is made. One call of `integers_from` makes one pair and returns.
The next call happens when the rest of that pair is asked for, and it
makes one more pair.

```text
s = integers_from(1)

    +---+---------+
    | 1 | promise |          the promise holds  lambda: integers_from(n + 1)
    +---+---------+          and the frame in which n is 1

after stream_rest(s)

    +---+---+     +---+---------+
    | 1 | o-+---->| 2 | promise |
    +---+---+     +---+---------+
```

Here is a list without end that takes the room of one pair. It grows by one
pair each time a new rest is asked for, and it keeps what has been
computed.

These few lines are the whole idea of a stream. For the rest of the course
we take the four names from the module `sicp`, as we took pairs and trees
from it:

```python
from sicp import stream, stream_first, stream_rest, empty_stream
```

The streams of the module work as ours do: a first item, and a rest that is
computed at the first request and then kept. They add two things. They
give a clear message when a function gets the wrong kind of value, and they
have a display:

```python
>>> s = integers_from(1)
>>> s
stream(1, <promise>)
>>> stream_first(stream_rest(stream_rest(s)))
3
>>> s
stream(1, stream(2, stream(3, <promise>)))
```

The display shows how far a stream has been computed. `<promise>` stands
for a rest that nobody has asked for yet. Displaying a stream computes
nothing.

`integers_from` did not have to change. It uses `stream`, and how a stream
is represented is the business of the three functions below the barrier,
as it was for the rational numbers of Week 6.

<!-- figure: trace
setup: from sicp import stream, stream_first, stream_rest
function: integers_from
program:
    s = integers_from(1)
    a = stream_first(s)
    t = stream_rest(s)
    u = stream_rest(t)
    again = stream_rest(s)
run: print(a, stream_first(u), again is t)
-->

Two mistakes are common in the first hour with streams. The first is a
rest without `lambda:`. Then the rest is an ordinary operand, which is
evaluated before `stream` is called, and a stream without end is computed
without end:

```python skip
def integers_from(n):
    return stream(n, integers_from(n + 1))      # RecursionError
```

The second is a rest that is not a stream. The module reports both when it
can:

```python
>>> stream(1, 2)
Traceback (most recent call last):
  ...
TypeError: stream needs a function as its second argument (lambda: ...), not 2
>>> stream_rest(stream(1, lambda: 2))
Traceback (most recent call last):
  ...
TypeError: the rest of stream(1, <promise>) must be a stream or empty_stream, not 2
```

> **Lisp connection.** In Scheme the constructor of a stream is the special
> form `cons-stream`. This is `integers_from` in SICP section 3.5.2:
>
> ```scheme
> (define (integers-starting-from n)
>   (cons-stream n (integers-starting-from (+ n 1))))
> ```
>
> `(cons-stream a b)` means `(cons a (delay b))`: a pair whose rest is a
> promise, as above. It must be a special form, because a function would
> evaluate `b` before it was called. That is our first mistake, the missing
> `lambda:`. The selectors are ordinary functions:
>
> ```scheme
> (define (stream-car stream) (car stream))
> (define (stream-cdr stream) (force (cdr stream)))
> ```

### 6. Taking items from a stream

A stream without end cannot be turned into a list, but its beginning can:

```python
def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n."""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items
```

```python
>>> take(integers_from(10), 5)
[10, 11, 12, 13, 14]
>>> s = integers_from(1)
>>> take(s, 3)
[1, 2, 3]
>>> s
stream(1, stream(2, stream(3, <promise>)))
```

The empty stream is one value, so `s is empty_stream` asks whether a
stream has no items. Look at the `if` in the loop. The rest is asked for
only when one more item is wanted, so `take(s, 3)` computes three items and
not four. With a stream that does not matter much when an item is one
addition. It matters when the next item is expensive, and when there is no
next item to be found at all.

The item at one position is found by a walk:

```python
def stream_ref(s, n):
    """Return the item at position n of the stream s. The first item has
    position 0."""
    while n > 0:
        s = stream_rest(s)
        n = n - 1
    return stream_first(s)
```

```python
>>> stream_ref(integers_from(1), 5000)
5001
```

This call made `integers_from` call itself 5000 times, and no
`RecursionError` stopped it. The calls were not inside each other. Each
call returned a stream at once, and the next call came later, when
`stream_ref` asked for the rest. **A recursive call that is delayed does
not make the recursion deep.** That is why a function on streams may be
recursive where a function on Python lists needs a loop.

`take` and `stream_ref` themselves are loops, because they do not delay
anything: they walk until they have what was asked for.

#### Try it now [Core live] — how far has it been computed? (5 minutes)

Predict what each line displays. The last five lines depend on each
other.

```text
>>> s = integers_from(5)
>>> t = stream_rest(stream_rest(s))
>>> stream_first(t)
>>> s
>>> t
>>> take(s, 4)
>>> t
```

<details>
<summary>Reveal solution</summary>

```python
>>> s = integers_from(5)
>>> t = stream_rest(stream_rest(s))
>>> stream_first(t)
7
>>> s
stream(5, stream(6, stream(7, <promise>)))
>>> t
stream(7, <promise>)
>>> take(s, 4)
[5, 6, 7, 8]
>>> t
stream(7, stream(8, <promise>))
```

`t` is not a copy of a part of `s`. It is the third pair of `s` itself.
When `take(s, 4)` asks for the fourth item, the rest of that pair is
computed, and `t` shows it as well.

</details>

### 7. Map and filter

The functions of Week 7 for sequences can be written for streams. Each
computes a first item and delays everything else:

```python
def stream_map(f, s):
    """Return the stream of f(x) for the items x of the stream s."""
    if s is empty_stream:
        return empty_stream
    return stream(f(stream_first(s)), lambda: stream_map(f, stream_rest(s)))

def stream_filter(keep, s):
    """Return the stream of the items x of the stream s for which keep(x)
    is true."""
    while s is not empty_stream and not keep(stream_first(s)):
        s = stream_rest(s)
    if s is empty_stream:
        return empty_stream
    return stream(stream_first(s), lambda: stream_filter(keep, stream_rest(s)))
```

```python
>>> squares = stream_map(lambda x: x * x, integers_from(1))
>>> take(squares, 6)
[1, 4, 9, 16, 25, 36]
>>> threes = stream_filter(lambda x: x % 3 == 0, integers_from(1))
>>> take(threes, 5)
[3, 6, 9, 12, 15]
>>> stream_ref(stream_filter(lambda y: y % 7 == 1, squares), 3)
169
```

`stream_map` applies `f` to the first item at once, because a stream
always has its first item. The call of itself is delayed, so it happens
when the rest is asked for.

`stream_filter` must find its first item before it can return, and that
may take many steps. The steps over the items that are not kept are a
loop: they are not delayed, and a recursive call for each of them would be
a call inside a call. The call for the *rest* of the result is delayed, as
in `stream_map`.

A stream may also end:

#### Try it now [Core live] — a stream that ends (5 minutes)

Write `stream_range(a, b)`, the stream of the integers from `a` up to
`b - 1`, like `range(a, b)`. If `a >= b`, the stream is empty.

<details>
<summary>Reveal solution</summary>

```python
def stream_range(a, b):
    """Return the stream of the integers a, a + 1, ..., b - 1.

    >>> take(stream_range(3, 7), 10)
    [3, 4, 5, 6]
    >>> stream_range(5, 5)
    empty_stream
    """
    if a >= b:
        return empty_stream
    return stream(a, lambda: stream_range(a + 1, b))
```

```python
>>> big = stream_range(0, 10 ** 12)
>>> stream_ref(big, 1000)
1000
```

The last thunk returns `empty_stream`, which is a stream. The stream of a
million million integers is made in one step, because only its first item
is computed.

</details>

Now the program of last week can be written a third time. It asks for the
second prime number in an interval. The predicate keeps a list of the
numbers that it has tested:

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
>>> primes = stream_filter(is_prime, stream_range(10000, 1000000))
>>> stream_first(stream_rest(primes))
10009
>>> len(tested)
10
```

Ten numbers were tested, 10000 to 10009, as with the lazy `filter` of
Week 12. The other 989,990 numbers of the interval were never computed,
and neither were their tests.

> **Lisp connection.** This is how SICP section 3.5.1 writes the program,
> and the two functions that it uses:
>
> ```scheme
> (stream-car
>  (stream-cdr
>   (stream-filter prime?
>                  (stream-enumerate-interval 10000 1000000))))
>
> (define (stream-map proc s)
>   (if (stream-null? s)
>       the-empty-stream
>       (cons-stream (proc (stream-car s))
>                    (stream-map proc (stream-cdr s)))))
>
> (define (stream-filter pred stream)
>   (cond ((stream-null? stream) the-empty-stream)
>         ((pred (stream-car stream))
>          (cons-stream (stream-car stream)
>                       (stream-filter pred
>                                      (stream-cdr stream))))
>         (else (stream-filter pred (stream-cdr stream)))))
> ```
>
> `stream-map` is our `stream_map`, word for word. In `stream-filter` the
> last clause calls the function again for an item that is not kept. That
> is a tail call, which Scheme carries out as a loop (Week 4). Python does
> not, so we wrote the loop.

The stages of such a pipeline work as the generators of last week did. One
item at a time passes through all of them:

```python
def loud_square(x):
    print("squaring", x)
    return x * x
```

```python
>>> squares = stream_map(loud_square, integers_from(1))
squaring 1
>>> large = stream_filter(lambda y: y > 10, squares)
squaring 2
squaring 3
squaring 4
>>> take(large, 2)
squaring 5
[16, 25]
```

Making the stream `squares` computes its first item, and no more. Making
`large` asks for squares until one of them is kept. `take` then asks for
one item more.

<!-- figure: trace
setup: from sicp import stream, stream_first, stream_rest, empty_stream
function: integers_from
function: stream_map
function: take
given: take
program:
    s = integers_from(1)
    doubles = stream_map(lambda x: 2 * x, s)
    a = take(doubles, 3)
run: print(a)
-->

### 8. A stream remembers

A stream is a value. Reading it changes nothing that a program can see,
so it can be read as often as we like, and only the first reading costs
work:

```python
def loud_from(n):
    """Return the stream n, n + 1, ..., and print a line for each item that
    is computed."""
    print("computing", n)
    return stream(n, lambda: loud_from(n + 1))
```

```python
>>> s = loud_from(1)
computing 1
>>> take(s, 3)
computing 2
computing 3
[1, 2, 3]
>>> take(s, 3)
[1, 2, 3]
>>> take(s, 4)
computing 4
[1, 2, 3, 4]
```

Compare a generator of last week, which is a place in a series and not a
series:

```python
>>> g = (k for k in range(1, 100))
>>> [next(g), next(g), next(g)]
[1, 2, 3]
>>> [next(g), next(g), next(g)]
[4, 5, 6]
```

The name `s` always means the same series, from its first item on. The
name `g` means "what is left", and every `next` changes that. A stream can
therefore be shared without care: two functions that both read `s` do not
disturb each other, and what one of them has computed, the other finds
ready.

The memory is what the promise of section 4 added to the thunk. With
plain thunks a stream would still be right, but every reading would compute
its items again.

The two kinds of lazy series work together. A generator function can walk
over a stream:

```python
def items(s):
    """Yield the items of the stream s, one after the other."""
    while s is not empty_stream:
        yield stream_first(s)
        s = stream_rest(s)
```

```python
>>> [x * x for x in items(stream_range(1, 6)) if x % 2 == 1]
[1, 9, 25]
>>> for x in items(integers_from(1)):
...     if x * x > 200:
...         break
>>> x
15
```

With `items`, the `for` statement and everything else of Week 12 work on
streams. The other direction, a stream that takes its items from an
iterator, is problem 11 of the practice set.

#### Try it now [Core live] — two streams, item by item (6 minutes)

Write `add_streams(s, t)`. Its result is the stream of the sums of the
items of `s` and `t` at the same positions: the first of `s` plus the first
of `t`, the second plus the second, and so on. The result ends where the
shorter stream ends.

<details>
<summary>Reveal solution</summary>

```python
def add_streams(s, t):
    """Return the stream of the sums of the items of s and t at the same
    positions.

    >>> take(add_streams(integers_from(1), integers_from(10)), 4)
    [11, 13, 15, 17]
    >>> take(add_streams(stream_range(0, 3), integers_from(5)), 9)
    [5, 7, 9]
    """
    if s is empty_stream or t is empty_stream:
        return empty_stream
    return stream(stream_first(s) + stream_first(t),
                  lambda: add_streams(stream_rest(s), stream_rest(t)))
```

```python
>>> s = loud_from(1)
computing 1
>>> sums = add_streams(s, s)
>>> take(sums, 3)
computing 2
computing 3
[2, 4, 6]
```

The two rests are asked for inside the thunk. If they stood outside, as in
`rest_s = stream_rest(s)` before the `return`, the function would compute
one item more of each stream than anybody has asked for.

</details>

#### Try it now [Extension] — one stream after another (5 minutes)

Write `stream_append(s, t)`: the items of `s`, followed by the items of
`t`. Then say what the first three items of
`stream_append(integers_from(1), integers_from(100))` are, and at which
position the 100 stands.

<details>
<summary>Reveal solution</summary>

```python
def stream_append(s, t):
    """Return the stream of the items of s, followed by the items of t.

    >>> take(stream_append(stream_range(1, 3), stream_range(7, 9)), 10)
    [1, 2, 7, 8]
    >>> take(stream_append(stream_range(1, 3), integers_from(7)), 4)
    [1, 2, 7, 8]
    """
    if s is empty_stream:
        return t
    return stream(stream_first(s), lambda: stream_append(stream_rest(s), t))
```

```python
>>> take(stream_append(integers_from(1), integers_from(100)), 3)
[1, 2, 3]
```

The 100 stands at no position: the first stream never ends, so the second
is never reached. Two streams without end are combined by taking items
from both in turns, which is problem 8 of the practice set.

</details>

---

## Hour 3 — Streams without end

### 9. Streams that are defined by themselves

`integers_from` described a stream without end with a function that calls
itself. There is a second way, which needs no function at all:

```python
>>> ones = stream(1, lambda: ones)
>>> take(ones, 5)
[1, 1, 1, 1, 1]
>>> ones
stream(1, <this stream again>)
```

The stream `ones` is defined by itself: its first item is 1, and its rest
is `ones`. In an ordinary assignment that would be an error, because the
name on the left is not bound yet when the right side is evaluated. Here
the name stands in the body of a thunk, and a name in a thunk is looked up
when the thunk is called (section 2). By then the assignment is done. The
stream has one pair, and the rest of that pair is the pair itself.

With `add_streams` of the last exercise, a stream can be defined by itself
and still have new items:

```python
>>> integers = stream(1, lambda: add_streams(ones, integers))
>>> take(integers, 6)
[1, 2, 3, 4, 5, 6]
```

Read the definition as a sentence: the integers are 1, followed by the
sums of `ones` and the integers.

```text
        1   1   1   1   1  ...      ones
    +   1   2   3   4   5  ...      integers
    --------------------------
    1   2   3   4   5   6  ...      integers
```

The bottom row is the top two rows added, moved one place to the right.
To compute its second item, `add_streams` needs the first item of
`integers`, which is given. To compute its third item, it needs the second
item, which has just been computed. Every item needs only items that come
before it, and the stream remembers them.

<!-- figure: trace
setup: from sicp import stream, stream_first, stream_rest, empty_stream
function: add_streams
program:
    ones = stream(1, lambda: ones)
    integers = stream(1, lambda: add_streams(ones, integers))
    two = stream_rest(integers)
    three = stream_rest(two)
run: print(stream_first(three))
-->

The Fibonacci numbers are defined by themselves in the same way, with two
items to start from:

```python
>>> fibs = stream(0, lambda: stream(1, lambda: add_streams(fibs, stream_rest(fibs))))
>>> take(fibs, 12)
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
```

```text
            0   1   1   2   3   5  ...      fibs
        +   1   1   2   3   5   8  ...      the rest of fibs
        --------------------------
    0   1   1   2   3   5   8  13  ...      fibs
```

Each Fibonacci number is computed with one addition, because the two
numbers before it are kept in the stream. The tree recursion of Week 8
computed them again and again, and needed a memo table in Week 10 to stop
that. A stream is its own memo table.

A definition by itself needs enough items to start from. With one item too
few, the first rest that is asked for needs itself, and the module says so:

```python
>>> lost = stream(0, lambda: add_streams(lost, stream_rest(lost)))
>>> stream_rest(lost)
Traceback (most recent call last):
  ...
RecursionError: the rest of stream(0, <promise>) is needed to compute itself
```

One more tool, and many series have a definition of one line:

```python
def scale_stream(s, k):
    """Return the stream of the items of the stream s, each multiplied by k."""
    return stream_map(lambda x: x * k, s)
```

```python
>>> doubles = stream(1, lambda: scale_stream(doubles, 2))
>>> take(doubles, 10)
[1, 2, 4, 8, 16, 32, 64, 128, 256, 512]
```

> **Lisp connection.** SICP section 3.5.2 calls these definitions
> *implicit*: the stream is described by a property that it has, and not by
> a procedure that makes one item after the other.
>
> ```scheme
> (define ones (cons-stream 1 ones))
>
> (define integers (cons-stream 1 (add-streams ones integers)))
>
> (define fibs
>   (cons-stream 0
>                (cons-stream 1
>                             (add-streams (stream-cdr fibs)
>                                          fibs))))
> ```
>
> Because `cons-stream` is a special form, Scheme needs no `lambda` here,
> and the definitions read like equations.

#### Try it now [Core live] — what does the definition say? (5 minutes)

Predict what each `take` displays, and the display of `b` at the end.

```text
>>> a = stream(1, lambda: add_streams(a, a))
>>> take(a, 5)
>>> b = stream(1, lambda: stream(2, lambda: b))
>>> take(b, 5)
>>> c = stream(0, lambda: stream_map(lambda x: x + 3, c))
>>> take(c, 4)
>>> b
```

<details>
<summary>Reveal solution</summary>

```python
>>> a = stream(1, lambda: add_streams(a, a))
>>> take(a, 5)
[1, 2, 4, 8, 16]
>>> b = stream(1, lambda: stream(2, lambda: b))
>>> take(b, 5)
[1, 2, 1, 2, 1]
>>> c = stream(0, lambda: stream_map(lambda x: x + 3, c))
>>> take(c, 4)
[0, 3, 6, 9]
>>> b
stream(1, stream(2, <this stream again>))
```

Every item of `a` after the first is an item of `a` added to itself: the
powers of two. `b` has two pairs, and the rest of the second pair is the
first one. Every item of `c` after the first is the item before it plus
3.

</details>

#### Try it now [Core live] — the factorials (6 minutes)

Write `mul_streams(s, t)`, which is `add_streams` with products in place
of sums. Then define the stream `factorials` by itself. Its items are 1!,
2!, 3!, ..., which is 1, 2, 6, 24, 120, ...

<details>
<summary>Reveal solution</summary>

```python
def mul_streams(s, t):
    """Return the stream of the products of the items of s and t at the same
    positions.

    >>> take(mul_streams(integers_from(1), integers_from(1)), 5)
    [1, 4, 9, 16, 25]
    """
    if s is empty_stream or t is empty_stream:
        return empty_stream
    return stream(stream_first(s) * stream_first(t),
                  lambda: mul_streams(stream_rest(s), stream_rest(t)))

factorials = stream(1, lambda: mul_streams(factorials, integers_from(2)))
```

```python
>>> take(factorials, 7)
[1, 2, 6, 24, 120, 720, 5040]
```

```text
        1   2    6   24  ...      factorials
    *   2   3    4    5  ...      integers_from(2)
    ------------------------
    1   2   6   24  120  ...      factorials
```

</details>

### 10. The sieve of Eratosthenes

The oldest method for finding prime numbers works on the whole series of
the integers from 2 on. Keep the first number, 2, and strike out all its
multiples. The first number that is left, 3, is a prime. Keep it, and
strike out its multiples. The first number that is left, 5, is a prime;
and so on.

```text
    2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 ...
    keep 2, strike out its multiples
       3     5     7     9    11    13    15    17 ...
    keep 3, strike out its multiples
             5     7          11    13          17 ...
    keep 5, strike out its multiples
                   7          11    13          17 ...
```

With streams the method is its own description:

```python
def sieve(s):
    """Return the stream of the prime numbers, if s is the stream 2, 3, 4,
    ... Keep the first item of s, strike out its multiples from the rest of
    s, and sieve what is left."""
    p = stream_first(s)
    return stream(p, lambda: sieve(stream_filter(lambda x: x % p != 0,
                                                 stream_rest(s))))
```

```python
>>> primes = sieve(integers_from(2))
>>> take(primes, 12)
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
>>> stream_ref(primes, 99)
541
```

No bound is given anywhere. The program does not say how many primes it
will find or how far it will look. It describes all the primes, and
`take` and `stream_ref` decide how many of them are computed.

The sieve has a price, which the picture shows. Every prime adds one
filter, and a number reaches the end only after it has passed all the
filters before it. Each filter asks the filter before it for its next
item, so one request at the end is a call inside a call inside a call, as
deep as there are filters. Python allows about a thousand calls inside each
other (Week 4), and each filter needs two of them. So this sieve gives
fewer than 500 primes and then stops:

```python
>>> stream_ref(primes, 600)
Traceback (most recent call last):
  ...
RecursionError: maximum recursion depth exceeded
```

A second definition does not have this limit. A number is a prime if no
prime up to its square root divides it, and the primes up to its square
root are items of the very stream that we are defining:

```python
def is_prime(n):
    """Return True if no item p of the stream primes with p * p <= n
    divides n."""
    s = primes
    while stream_first(s) ** 2 <= n:
        if n % stream_first(s) == 0:
            return False
        s = stream_rest(s)
    return True

primes = stream(2, lambda: stream_filter(is_prime, integers_from(3)))
```

```python
>>> take(primes, 12)
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
>>> stream_ref(primes, 999)
7919
```

`primes` is defined with `is_prime`, and `is_prime` reads `primes`. The
circle does no harm, for the same reason as before: the test of a number
`n` needs only primes that are much smaller than `n`, and they are in the
stream already when `n` is tested. This stream has one filter, however far
it is computed.

> **Lisp connection.** Both definitions are from SICP section 3.5.2:
>
> ```scheme
> (define (sieve stream)
>   (cons-stream
>    (stream-car stream)
>    (sieve (stream-filter
>            (lambda (x)
>              (not (divisible? x (stream-car stream))))
>            (stream-cdr stream)))))
>
> (define primes (sieve (integers-starting-from 2)))
> ```
>
> ```scheme
> (define primes
>   (cons-stream
>    2
>    (stream-filter prime? (integers-starting-from 3))))
>
> (define (prime? n)
>   (define (iter ps)
>     (cond ((> (square (stream-car ps)) n) true)
>           ((divisible? n (stream-car ps)) false)
>           (else (iter (stream-cdr ps)))))
>   (iter primes))
> ```
>
> SICP draws the sieve as a signal-processing system: a stream flows
> through a chain of filters, and every prime that comes out builds one
> more filter into the chain.

### 11. A computation as a stream

Week 3 computed a square root by improving a guess in a loop. The guess
was a state variable: each pass replaced it by a better one, and a test in
the loop decided when to stop. A stream can hold the *whole series* of
guesses, as one value:

```python
def sqrt_stream(x):
    """Return the stream of better and better approximations of the square
    root of x, beginning with 1.0."""
    def improve(guess):
        return (guess + x / guess) / 2
    guesses = stream(1.0, lambda: stream_map(improve, guesses))
    return guesses
```

```python
>>> take(sqrt_stream(2), 5)
[1.0, 1.5, 1.4166666666666665, 1.4142156862745097, 1.4142135623746899]
```

The stream `guesses` is defined by itself, like `doubles`: each guess
after the first is the improvement of the guess before it. The function
does not say how good the answer must be. That question belongs to the
program that uses the stream.

#### Try it now [Core live] — close enough (6 minutes)

Write `stream_limit(s, tolerance)`. It returns the first item of the
stream `s` that differs from the item before it by less than `tolerance`.
The stream has at least two items.

<details>
<summary>Reveal solution</summary>

```python
def stream_limit(s, tolerance):
    """Return the first item of the stream s that differs from the item
    before it by less than tolerance.

    >>> stream_limit(sqrt_stream(2), 0.001)
    1.4142135623746899
    >>> stream_limit(integers_from(1), 2)
    2
    """
    before = stream_first(s)
    s = stream_rest(s)
    while abs(stream_first(s) - before) >= tolerance:
        before = stream_first(s)
        s = stream_rest(s)
    return stream_first(s)
```

```python
>>> stream_limit(sqrt_stream(2), 0.1)
1.4166666666666665
>>> stream_limit(sqrt_stream(9), 0.000001)
3.0
```

</details>

In Week 3 the improving and the stopping stood in one loop. Now they are
two functions that know nothing of each other. `sqrt_stream` produces
guesses, and its user takes five of them, or as many as a tolerance asks
for, or looks at the series itself. Laziness makes that division
possible: the producer can describe a series without end, because the
consumer decides how much of it is computed.

A series of states can also stand for something that changes. In Week 10
a bank account was a function with a balance that was assigned to again
and again. Here is the same account without any assignment: the stream of
its balances, computed from the stream of the amounts that are withdrawn.

```python
def balances(balance, amounts):
    """Return the stream of the balances of an account: the balance at the
    start, and the balance after each amount of the stream amounts has
    been withdrawn."""
    if amounts is empty_stream:
        return stream(balance, lambda: empty_stream)
    return stream(balance, lambda: balances(balance - stream_first(amounts),
                                            stream_rest(amounts)))
```

```python
>>> take(balances(100, scale_stream(integers, 10)), 5)
[100, 90, 70, 40, 0]
```

Nothing changes in this program. Time has become a position in a stream.

> **Supporting.** A sum of many terms is a stream as well: the stream of
> its partial sums. The series 1 - 1/3 + 1/5 - 1/7 + ... adds up to π/4,
> but slowly: after fifteen terms the sum times 4 is 3.208. A function that
> takes a stream of approximations and returns a stream that comes closer
> faster needs only three neighbouring items for each of its own. Applied
> to the partial sums, and then to its own result, and so on, it gives
> 3.141592653589778 from the same fifteen terms, which is right in
> thirteen decimals. The program is in
> [`approximations.py`](../examples/approximations.py). It follows SICP
> section 3.5.3.

> **Lisp connection.** `sqrt-stream` is the first example of SICP section
> 3.5.3:
>
> ```scheme
> (define (sqrt-stream x)
>   (define guesses
>     (cons-stream 1.0
>                  (stream-map (lambda (guess)
>                                (sqrt-improve guess x))
>                              guesses)))
>   guesses)
> ```
>
> The chapter ends with a comparison of its two halves, the objects with
> state and the streams. That comparison is the next section.

### 12. Two views of time

The account now exists in two forms. Section 11 wrote it as a stream. Here
it is once more as an object, in the manner of Week 11.

```python
class Account:
    """A bank account: an object with a balance that changes."""
    def __init__(self, balance):
        self.balance = balance
    def withdraw(self, amount):
        self.balance = self.balance - amount
        return self.balance
```

```python
>>> shared = Account(100)
>>> shared.withdraw(10)
90
>>> shared.withdraw(25)
65
>>> two_amounts = stream(10, lambda: stream(25, lambda: empty_stream))
>>> take(balances(100, two_amounts), 3)
[100, 90, 65]
```

The object holds the *present*. After the two calls its balance is 65, and
the 100 and the 90 are gone. The stream holds the *history*: all three
balances are items of one value, and none of them is ever replaced.

As long as one person uses the account, the two forms say the same thing.
Now let two people share it. Peter withdraws 10, and Paul withdraws 25.
With the object this is easy to arrange. Both have a name for the same
object (Week 10), and each calls `withdraw`. If Peter is first, the
balances are 100, 90, 65. If Paul is first, they are 100, 75, 65. Which
of the two happens is not written in the program. It is decided when the
program runs, by who comes first.

So far the end is the same, 65. But a withdrawal is not one step. The
method reads the balance, and then it writes a new one. Let us write the
two steps as two functions without parameters. They are thunks, as in
Hour 1: each holds a piece of the work, and whoever holds the thunks
decides when each piece is done.

```python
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
```

```python
>>> shared = Account(100)
>>> peter = withdrawal(shared, 10)
>>> paul = withdrawal(shared, 25)
>>> for step in [peter[0], peter[1], paul[0], paul[1]]:
...     step()
>>> shared.balance
65
```

Peter read and wrote, and then Paul read and wrote. Now let the steps of
the two come in another order.

```python
>>> shared = Account(100)
>>> peter = withdrawal(shared, 10)
>>> paul = withdrawal(shared, 25)
>>> for step in [peter[0], paul[0], peter[1], paul[1]]:
...     step()
>>> shared.balance
75
```

| Step | Peter | Paul | Balance |
|---|---|---|---|
| | | | 100 |
| 1 | reads 100 | | 100 |
| 2 | | reads 100 | 100 |
| 3 | writes 100 − 10 | | 90 |
| 4 | | writes 100 − 25 | 75 |

The bank has paid out 35, and the account has lost 25. No line of the
program is wrong. Paul computed the new balance from a 100 that was no
longer true at the moment of the write. The steps of the two withdrawals
were **interleaved**, and Peter's withdrawal was lost.

The figure runs the four steps in this order. The two frames of
`withdrawal` stay when the calls have returned, because `read` and
`write` were created in them (Week 5), so Peter and Paul each have a
`seen` of their own. Watch the two names `seen` and the balance of the
account. When both have read, all three are 100. When Peter has
written, the balance is 90, and Paul's `seen` is out of date.

<!-- figure: trace
objects: yes
class: Account
function: withdrawal
given: __init__
program:
    shared = Account(100)
    peter = withdrawal(shared, 10)
    paul = withdrawal(shared, 25)
    peter[0]()    # Peter reads
    paul[0]()     # Paul reads
    peter[1]()    # Peter writes
    paul[1]()     # Paul writes
run: print(shared.balance)
start: 18
-->

Each person keeps the order of their own steps, because nobody writes
before reading. That leaves six orders for the four steps.

| The order of the steps | Final balance |
|---|---|
| Peter reads, Peter writes, Paul reads, Paul writes | 65 |
| Paul reads, Paul writes, Peter reads, Peter writes | 65 |
| Peter reads, Paul reads, Peter writes, Paul writes | 75 |
| Paul reads, Peter reads, Peter writes, Paul writes | 75 |
| Peter reads, Paul reads, Paul writes, Peter writes | 90 |
| Paul reads, Peter reads, Paul writes, Peter writes | 90 |

Two of the six are right. A program whose result depends on such an order
has a **race**. A test runs the program once and sees one order, and the
same test may see another order tomorrow. The number of orders grows
fast: two activities of three steps each have 20, and two of ten steps
each have 184,756. Nobody can try them all. One has to *reason* about
them, and Week 10 said why that is hard: with state, the reader must
follow time.

#### Try it now [Core live] — three people, one account (6 minutes)

Peter, Paul, and Mary share an account with a balance of 100. Peter
deposits 10, Paul withdraws 20, and Mary withdraws half of what is in the
account. Below, each of the three is a function from the old balance to
the new one, and `after` applies a list of such functions in order.

```python
def after(balance, changes):
    """Return the balance after each function of the list changes has been
    applied to it, one after the other."""
    for change in changes:
        balance = change(balance)
    return balance

def deposit_10(balance):
    return balance + 10

def withdraw_20(balance):
    return balance - 20

def withdraw_half(balance):
    return balance - balance // 2
```

First suppose that each of the three is one step, and that the three
steps happen in some order. Predict what each of these lines displays.
Which balances can the account have afterwards?

```text
>>> after(100, [deposit_10, withdraw_20, withdraw_half])
>>> after(100, [deposit_10, withdraw_half, withdraw_20])
>>> after(100, [withdraw_20, deposit_10, withdraw_half])
>>> after(100, [withdraw_20, withdraw_half, deposit_10])
>>> after(100, [withdraw_half, deposit_10, withdraw_20])
>>> after(100, [withdraw_half, withdraw_20, deposit_10])
```

Then let each of the three be two steps: read the balance, then write the
new one. Find an order of the six steps after which the balance is 110.

<details>
<summary>Reveal solution</summary>

```python
>>> after(100, [deposit_10, withdraw_20, withdraw_half])
45
>>> after(100, [deposit_10, withdraw_half, withdraw_20])
35
>>> after(100, [withdraw_20, deposit_10, withdraw_half])
45
>>> after(100, [withdraw_20, withdraw_half, deposit_10])
50
>>> after(100, [withdraw_half, deposit_10, withdraw_20])
40
>>> after(100, [withdraw_half, withdraw_20, deposit_10])
40
```

Three steps have six orders, and the balance at the end is 35, 40, 45, or
50. Each of these is a correct result, because each comes from doing the
three things one after the other. Which of them the account gets is
decided by who comes first.

For the last question, let all three read first. Each of them sees 100.
Then Paul writes 80, Mary writes 50, and Peter writes 110 last. The
account holds 110, although 70 was paid out and only 10 was paid in. With
two steps for each person, results appear that no order of whole
withdrawals can give.

</details>

Does the stream escape this? `balances` contains no assignment, so there
are no two steps for anybody to get between. But `balances` takes *one*
stream of amounts, and Peter and Paul are two sources of amounts. Before
the account can be computed, the two streams must be merged into one.

```python
>>> peter_first = stream(10, lambda: stream(25, lambda: empty_stream))
>>> paul_first = stream(25, lambda: stream(10, lambda: empty_stream))
>>> take(balances(100, peter_first), 3)
[100, 90, 65]
>>> take(balances(100, paul_first), 3)
[100, 75, 65]
```

These are two different values, and both are possible histories of the
account. Which of them is *the* history depends on who came first, and
neither Peter's stream nor Paul's says so. Taking an amount from each in
turns (problem 8 of the practice set) does not help. Paul may come once a
year, and Peter cannot be made to wait for Paul. The merge must follow the
order in which the requests really arrive. The time that the stream had
removed is back, in the function that merges.

Here are the two views side by side.

| | An object with state | A stream of states |
|---|---|---|
| The program holds | the present | the whole history |
| Time is | the order in which statements run | a position in the stream |
| Equal expressions | can have different values | have the same value |
| Two users | share the object, and their steps can interleave | must be merged into one stream, in some order |
| Where the order matters | wherever the object is used | in the merge |

Neither view makes time go away. The object puts it everywhere: every
piece of code that touches the object must be read with the question what
else may have happened in between. The stream puts it in one place. The
merge has to know the order, and every other function is an ordinary
function, which has the same value for the same arguments and can be
tested with one call. That is the practical lesson. Shared state that
changes cannot be avoided, because the world has accounts. A design can
keep the part of the program that touches it small, and it can say where
that part is.

This weighs more when a program is not written by its reader. An AI
system that writes a program usually delivers tests that pass. A test is
one run, with one order of the steps. A race passes such a test, and it
may pass it a thousand times. It is found by a reader who asks three
questions. What is shared? Who can change it? What may happen between a
read and the write that depends on it?

> **Supporting.** Many AI chat systems are built in the stream view. The
> model that answers has no memory of the conversation. The program
> around it keeps the list of all messages so far, and it sends the whole
> list with every request. Each answer is computed from that history, as
> each balance in `balances` is computed from what came before. The
> conversation is a value, so it can be stored, sent to another machine,
> or continued from an earlier point. When two people write into one
> conversation at the same time, their messages must be merged, and the
> question of this section is back.

> **Lisp connection.** SICP section 3.5.5 ends chapter 3 with this
> comparison. Its account as a stream is our `balances`:
>
> ```scheme
> (define (stream-withdraw balance amount-stream)
>   (cons-stream
>    balance
>    (stream-withdraw (- balance (stream-car amount-stream))
>                     (stream-cdr amount-stream))))
> ```
>
> The book notes that this is a mathematical function with no assignment
> in it, and that a user who types amounts and watches the balances sees
> a system with state all the same. Then it lets Peter and Paul share an
> account, and it finds the trouble in the merge: the need to merge the
> inputs of different agents brings back the problems that the functional
> style was meant to remove. The steps that interleave are the subject of
> SICP section 3.4, *Concurrency: Time Is of the Essence*. The lost
> withdrawal is its Figure 3.29, and the exercise above is its
> Exercise 3.38. The section goes on to build the tools that make a read
> and a write one step that nobody can get between. This course stops at
> the question.

### 13. Lists, generators, and streams

There are now three ways to hold a series of values.

| | A list | A generator | A stream |
|---|---|---|---|
| Its items | all exist | are computed one at a time, and then forgotten | are computed one at a time, and then kept |
| The work is done | when the list is built | when an item is asked for | when an item is asked for the first time |
| It can be read | many times | once | many times |
| The item at position `k` | `s[k]`, in one step | no | `stream_ref(s, k)`, a walk |
| A series without end | is not possible | is possible | is possible |
| It can be defined by itself | no | no | yes |

A stream pays for its memory with memory. As long as a name is bound to
the beginning of a stream, every item that has been computed is kept:

```python
>>> numbers = integers_from(1)
>>> stream_ref(numbers, 3000)
3001
```

After these two lines `numbers` holds 3001 items. A generator that had
counted to 3001 would hold one number.

So choose by what the program needs. A list, when all items are needed and
there are not too many. A generator, when the items pass by once: it is
the tool that Python itself uses, in `for`, `map`, and `zip`. A stream,
when a lazy series must be a value: when it is read more than once, shared
by several readers, or defined in terms of itself.

The larger lesson of this week is about evaluation. A thunk separates the
*description* of a computation from the moment at which it is carried
out. Once the two are separate, a program can describe more than it will
ever compute, and it can let the user of a value decide how much of the
work is done.

---

## Summary

- Python evaluates the operands of a call before it applies the function
  (**applicative order**). A **thunk**, `lambda: expression`, delays an
  expression: nothing is evaluated when the thunk is made, and the
  expression is evaluated at every call.
- A name in a thunk is looked up **when the thunk is called**, in the
  frame in which the thunk was made. Thunks that a loop makes share the
  loop's names; a function call for each thunk gives each a frame of its
  own.
- A function can decide which of its operands are evaluated if the caller
  passes them as thunks. That is how a function can do the work of `if`,
  `and`, and `or`.
- A **promise** is a thunk with a memory: it computes its value at the
  first call and returns the same value from then on. It needs a flag,
  because the value itself may be `None` or false.
- A **stream** is the empty stream, or a first item and a promise for the
  rest. `stream(a, lambda: ...)` makes one, `stream_first` and
  `stream_rest` read it, and `stream_rest` computes the rest at the first
  request. The display shows how far a stream has been computed.
- Functions on streams compute a first item and **delay the rest**. A
  delayed recursive call is not a deep recursion. A walk that delays
  nothing, as in `take`, `stream_ref`, and the search of `stream_filter`,
  is a loop.
- A stream is a value. It can be read again without new work, and it can
  be shared. A generator is a place in a series, and it is used once.
- A stream can be **defined by itself**: `ones`, `integers`, `fibs`. The
  name is looked up when the rest is computed, and each item needs only
  items that come before it.
- A stream separates the description of a series from the decision how
  much of it to compute: the sieve describes all primes, and
  `sqrt_stream` describes all guesses. The user takes what is needed.
- An **object with state** holds the present, and time is the order in
  which the program runs. A **stream of states** holds the whole history
  as one value that never changes. When two activities share an object,
  their steps can **interleave**, and a result that depends on the order
  is a **race**: a test sees one order of many. With streams the requests
  of the two must be merged into one stream, and the merge has to know
  the order. Neither view removes time. A design decides where the
  program deals with it.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
base = 10

def scaled(k):
    return lambda: base * k

triple = scaled(3)
base = 2
print(triple(), scaled(5)())
```

**2.**

```python
seen = []

def note(x):
    seen.append(x)
    return x

def pick(flag, a, b):
    if flag:
        return a()
    return b()

chosen = pick(note(0), lambda: note(1), lambda: note(2))
chosen = chosen + pick(note(3), lambda: note(4), lambda: note(5))
print(chosen, seen)
```

**3.**

```python
adders = []
for step in [1, 2, 3]:
    adders.append(lambda x: x + step)
print([add(10) for add in adders])
```

**4.**

```python
count = [0]

def work():
    count[0] = count[0] + 1
    return None

def keep(compute):
    value = None
    def force():
        nonlocal value
        if value is None:
            value = compute()
        return value
    return force

kept = keep(work)
results = [kept(), kept(), kept()]
print(results, count)
```

**5.**

```python
from sicp import stream, stream_first, stream_rest

made = []

def squares_from(n):
    made.append(n)
    return stream(n * n, lambda: squares_from(n + 1))

sq = squares_from(1)
p = stream_first(stream_rest(sq))
q = stream_first(stream_rest(stream_rest(sq)))
r = stream_first(stream_rest(sq))
print(p, q, r, made)
```

**6.**

```python
from sicp import stream, stream_first, stream_rest

def add_streams(s, t):
    return stream(stream_first(s) + stream_first(t),
                  lambda: add_streams(stream_rest(s), stream_rest(t)))

puzzle = stream(1, lambda: stream(3, lambda: add_streams(puzzle, stream_rest(puzzle))))
walk = puzzle
found = []
for _ in range(6):
    found.append(stream_first(walk))
    walk = stream_rest(walk)
print(found)
```

**7.**

```python
class Till:
    def __init__(self, coins):
        self.coins = coins

def taking(till, n):
    seen = []
    def read():
        seen.append(till.coins)
    def write():
        till.coins = seen[0] - n
    return [read, write]

till = Till(50)
ann = taking(till, 10)
bob = taking(till, 20)
for act in [ann[0], bob[0], bob[1], ann[1]]:
    act()
middle = till.coins
for act in taking(till, 5):
    act()
print(middle, till.coins)
```

**8.**

```python
from sicp import stream, stream_first, stream_rest

def count_up(n):
    return stream(n, lambda: count_up(n + 1))

def count_gen(n):
    while True:
        yield n
        n = n + 1

lazy = count_up(1)
gen = count_gen(1)
from_stream = [stream_first(stream_rest(lazy)), stream_first(stream_rest(lazy))]
from_generator = [next(gen), next(gen)]
print(from_stream, from_generator, lazy)
```

<details>
<summary>Reveal answers</summary>

```python
>>> print(triple(), scaled(5)())
6 10
>>> print(chosen, seen)
6 [0, 2, 3, 4]
>>> print([add(10) for add in adders])
[13, 13, 13]
>>> print(results, count)
[None, None, None] [3]
>>> print(p, q, r, made)
4 9 4 [1, 2, 3]
>>> print(found)
[1, 3, 4, 7, 11, 18]
>>> print(middle, till.coins)
40 35
>>> print(from_stream, from_generator, lazy)
[2, 2] [1, 2] stream(1, stream(2, <promise>))
```

- Item 1: the thunk looks `base` up when it is called, and then `base` is
  2. The name `k` is in the frame of the call `scaled(3)`, where it stays 3.
- Item 2: the conditions `note(0)` and `note(3)` are ordinary operands,
  which are evaluated at once. Of the four thunks, `pick` calls two: the
  one for a false flag in the first call, and the one for a true flag in
  the second.
- Item 3: the three functions share the name `step`, and when they are
  called the loop is over and `step` is 3.
- Item 4: `work` returns `None`, so `value` stays `None`, and the test
  `value is None` is true at every call. The function `work` runs three
  times. A promise needs a flag of its own.
- Item 5: the second call of `stream_rest(sq)` in the line for `q` and
  the call in the line for `r` find the rest ready. `squares_from` runs
  once for each of the three items.
- Item 6: after its first two items, each item of `puzzle` is the sum of
  the two items before it, as in `fibs`, but the series begins with 1 and
  3.
- Item 7: Ann and Bob both read 50 before either of them writes. Bob
  writes 30, and then Ann writes 40 over it, so the 20 coins that Bob
  took are not counted. The third taking runs its two steps with nothing
  in between, and it leaves 35.
- Item 8: `stream_rest(lazy)` is the same stream each time, so both
  readings give 2. Each `next` moves the generator on. The stream shows
  what it has computed: two items.

</details>

---

## Looking ahead

Exam 9 takes place next week. It covers Weeks 12 and 13: iterators and
generators, and lazy evaluation.

This week we decided when an expression is evaluated, with `lambda:`
written by hand in every place. The rule that Python itself follows was
fixed long before our programs ran. But an evaluation rule is a program
too. Next week we begin to write that program: an **interpreter**, which
reads an expression as data and computes its value. The first one is a
calculator in the notation of Lisp, and it is where `try` and `raise`
arrive. Once the evaluator is ours, the question of this week has a new
answer: a language evaluates its operands when its evaluator says so.
