# Week 5 Lecture Notes — Higher-Order Functions

> Part II · Abstraction with Functions · Reading: *Composing Programs* 1.6
> (every subsection except Function Decorators); *SICP* 1.3

---

## Student route

- **Core:** pass a function as an argument; write a `lambda` expression;
  write a function that returns a function; explain with frames and their
  parents where an inner function finds its names.
- **Practice:** work through the [Week 5 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–14 are Intermediate, like Problem 3; and
  problems 15–16 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–16 when you can. Problem 17 asks for
  tests, not for a function: you write the tests that tell a right function
  from wrong ones (Standard). The [examples](../examples/) are complete
  programs that you can run and change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions: [In Range](../../week02/practice/README.md#p04-in-range)
  (Week 2, problem 4: a predicate that returns a comparison) and
  [Factorial](../../week03/practice/README.md#p02-factorial) (Week 3,
  problem 2: a loop that accumulates a product). On the website,
  **Start over** gives the empty starter back.
- **Supporting ideas:** currying, the reason why Newton's method works, and
  the keyword arguments of `print` matter less this week than passing,
  making, and returning functions.
- **Lisp connection:** boxes marked *Lisp connection* show the Scheme
  procedures of SICP section 1.3, from which this lecture is taken. They are
  not examined.

**Examinations.** Exam 3 takes place this week. It covers Week 4: recursion.
Higher-order functions are not part of it. The material of this lecture is
examined in Exam 4, next week.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Recognise a pattern that several functions share, and write it once as a
   function that takes a function as an argument.
2. Read and write `lambda` expressions, and decide when a `def` statement is
   the better choice.
3. Define a function inside a function, and explain with frames and their
   parents how the inner function finds the names of the outer one.
4. Write functions that return functions, such as `make_adder`, `compose`,
   and `repeated`.
5. Trace a call that passes or returns a function, with the substitution
   model and with an environment diagram.
6. Use a function as a general method: find a fixed point, damp a function,
   and find a zero of a function with Newton's method.
7. Give a parameter a default value, and pass an argument by keyword.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | What do several functions have in common? | Write a pattern once, as a function that takes a function; pass functions with `lambda` |
| 2 | How does a function make a new function? | Write functions that return functions; draw frames with their parents |
| 3 | What can a general method do? | Find fixed points, roots, and zeros with one function that takes the problem as an argument |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Functions as arguments

### 1. Three functions with the same shape

Here are three functions in the style of last week. The first adds the
integers from 1 to `n`, the second adds their squares, and the third adds
their cubes.

```python
def sum_to(n):
    """Return 1 + 2 + ... + n."""
    if n == 0:
        return 0
    return n + sum_to(n - 1)

def sum_squares(n):
    """Return 1*1 + 2*2 + ... + n*n."""
    if n == 0:
        return 0
    return n * n + sum_squares(n - 1)

def sum_cubes(n):
    """Return 1*1*1 + 2*2*2 + ... + n*n*n."""
    if n == 0:
        return 0
    return n * n * n + sum_cubes(n - 1)
```

```python
>>> sum_to(4)
10
>>> sum_squares(4)
30
>>> sum_cubes(4)
100
```

Read the three bodies side by side. They are the same text, except in one
place:

```text
def <name>(n):
    if n == 0:
        return 0
    return <a term computed from n> + <name>(n - 1)
```

We have typed one idea three times. If the idea had a mistake, we would have
to repair it three times. And the idea itself, *add up the terms from 1 to
`n`*, appears nowhere in the program: it has no name, so we cannot talk
about it.

We met this situation in Week 1, with numbers. The expressions `3 * 3`,
`5 * 5`, and `12 * 12` share a shape, and the part that varies became the
parameter of `square(x)`. Here the part that varies is not a number. It is a
*computation*: what to do with `n` before adding. To make it a parameter, we
must be able to pass a computation as an argument. In Python, a computation
that can be passed around is a function.

### 2. A function is a value

Week 1 showed that a function is a value: the name `max` is bound to a
function, and `largest = max` binds a second name to the same function. This
week we use that fact seriously. If a function is a value, it can be an
argument.

```python
def square(x):
    return x * x

def successor(x):
    return x + 1

def apply_twice(f, x):
    """Return f(f(x)).

    >>> apply_twice(square, 3)
    81
    """
    return f(f(x))
```

```python
>>> apply_twice(square, 3)
81
>>> apply_twice(successor, 3)
5
>>> apply_twice(abs, -3)
3
```

In the call `apply_twice(square, 3)`, the first argument is the name
`square`, without parentheses. Its value is the function. The parameter `f`
is bound to that function in the frame of the call, and the body `f(f(x))`
calls it twice. The figure shows the frame.

<!-- figure: trace
view: frames
function: square
function: successor
function: apply_twice
run: print(apply_twice(square, 3))
run: print(apply_twice(successor, 3))
-->

Two expressions look alike and mean different things:

| Expression | Its value |
|---|---|
| `square` | the function itself |
| `square(3)` | 9, the result of calling the function |

Passing the second where the first is expected is the most common mistake of
this week:

```python
>>> apply_twice(square(3), 3)
Traceback (most recent call last):
  ...
TypeError: 'int' object is not callable
```

The operand `square(3)` is evaluated before the call, as every operand is.
So `f` is bound to 9, and `f(x)` tries to call the number 9.

A function that takes a function as an argument, or that returns a function
as its value, is called a **higher-order function**. `apply_twice` is one.
This hour is about functions as arguments. The next hour is about functions
as return values.

### 3. The pattern as a function: `summation`

Now the part that varied in section 1 can become a parameter. We call it
`term`: a function that takes an index and returns the term for that index.

```python
def summation(n, term):
    """Return term(1) + term(2) + ... + term(n).

    >>> summation(4, square)
    30
    """
    if n == 0:
        return 0
    return term(n) + summation(n - 1, term)

def identity(x):
    return x

def cube(x):
    return x * x * x
```

```python
>>> summation(4, identity)
10
>>> summation(4, square)
30
>>> summation(4, cube)
100
```

`summation` is the shape of section 1, with `term(n)` in the place that
varied. The recursive call passes `term` on unchanged, so that every call
uses the same function. The three functions of section 1 are now three
uses of one idea:

| Section 1 | With `summation` |
|---|---|
| `sum_to(n)` | `summation(n, identity)` |
| `sum_squares(n)` | `summation(n, square)` |
| `sum_cubes(n)` | `summation(n, cube)` |

The substitution model works as before. An argument that is a function is
put in place of its parameter, exactly as a number is.

<!-- figure: eval
function: square
function: cube
function: summation
expand: yes
expr: summation(3, square)
expr: summation(2, cube)
-->

A new kind of sum now costs one small function. The sum

```text
  8       8        8
───── + ───── + ────── + ...
1 × 3   5 × 7   9 × 11
```

comes closer and closer to π. Its term with the index `k` is
8 / ((4`k` − 3)(4`k` − 1)):

```python
def pi_term(k):
    return 8 / ((4 * k - 3) * (4 * k - 1))
```

```python
>>> summation(100, pi_term)
3.1365926848388144
>>> summation(500, pi_term)
3.1405926538397897
```

The sum approaches π slowly, but we did not have to think about adding at
all. We said what one term is, and `summation` did the rest.

> **Lisp connection.** This is the procedure `sum` of SICP section 1.3.1:
>
> ```scheme
> (define (sum term a next b)
>   (if (> a b)
>       0
>       (+ (term a)
>          (sum term (next a) b))))
> ```
>
> `sum` adds the terms for the indices from `a` to `b`. It takes two
> procedures. `term` computes the term for an index, as ours does. `next`
> computes the following index from the current one, so the indices need not
> go up by 1. Our `summation` always runs from 1 to `n` in steps of 1.
> Practice problem 6 asks for the general form. SICP remarks that
> mathematicians invented the Σ notation for the same reason: to talk about
> summation itself and not only about particular sums.

#### Try it now [Core live] — two sums from one function (6 minutes)

Use `summation`. Do not write a loop or a recursion of your own.

- `sum_odds(n)` returns the sum of the first `n` odd numbers: 1 + 3 + 5 + ...
- `harmonic(n)` returns 1 + 1/2 + 1/3 + ... + 1/`n`.

Define a small function for the term of each sum first.

<details>
<summary>Reveal solution</summary>

```python
def odd(k):
    return 2 * k - 1

def sum_odds(n):
    """Return the sum of the first n odd numbers.

    >>> sum_odds(5)
    25
    >>> sum_odds(1)
    1
    >>> sum_odds(0)
    0
    """
    return summation(n, odd)

def reciprocal(k):
    return 1 / k

def harmonic(n):
    """Return 1 + 1/2 + ... + 1/n.

    >>> harmonic(1)
    1.0
    >>> harmonic(2)
    1.5
    >>> harmonic(4)
    2.083333333333333
    """
    return summation(n, reciprocal)
```

The `k`-th odd number is 2`k` − 1. Try `sum_odds` for a few arguments: the
results are 1, 4, 9, 16, 25. The sum of the first `n` odd numbers is `n`
squared.

Both solutions needed a helper function that is used exactly once. The next
section removes that cost.

</details>

### 4. Functions without a name: `lambda`

The functions `odd`, `reciprocal`, and `pi_term` exist only to be passed to
`summation`. Each of them needs a `def` statement and a name, although
nobody will ever call it by that name. Python has an expression that creates
a function on the spot:

```python
>>> summation(5, lambda k: 2 * k - 1)
25
>>> summation(4, lambda k: 1 / k)
2.083333333333333
```

A **lambda expression** has three parts:

```text
lambda k: 2 * k - 1
  │    │  └───┬───┘
  │    │      └── the body: one expression, whose value is returned
  │    └── the parameters, separated by commas
  └── the keyword
```

Read it as "the function that takes `k` and returns `2 * k - 1`". Four
facts about lambda expressions:

- A lambda expression is an **expression**. Its value is a function. It does
  not bind any name.
- The body is **one expression**. There is no `return`: the value of the
  body is returned. Statements are not allowed in the body, so there is no
  assignment and no `while`. A choice is written as a conditional expression.
- There may be any number of parameters, also none: `lambda: 42`.
- The body extends as far to the right as possible. To call a lambda
  expression directly, put the whole expression in parentheses.

```python
>>> (lambda x: x * x)(4)
16
>>> (lambda a, b: a + b)(3, 4)
7
>>> lambda x: x * x
<function <lambda> at 0x...>
```

The last line shows that the value is a function. The interpreter displays
it with the name `<lambda>`, because the function has no name of its own.
(The number after `at` differs from one run to the next.)

A `def` statement does two things: it creates a function, and it binds a
name to it. A lambda expression does only the first. So these two
definitions give the name `double` the same meaning:

```python
def double(x):
    return 2 * x

double = lambda x: 2 * x
```

```python
>>> double(21)
42
```

When a call applies a function that a lambda expression made, the same rule
holds as for every function: put the arguments in place of the parameters
in the body.

<!-- figure: eval
function: summation
expand: yes
expr: (lambda x: x * x)(4)
expr: summation(3, lambda k: 2 * k - 1)
-->

**When to use which.** Use a lambda expression for a short function that is
needed in one place, as an argument or as a return value. Use `def` for
everything else: a function that deserves a name, needs a docstring with
examples, or needs statements. A function made by `def` also knows its own
name, and error messages show it. If you have to read a lambda expression
twice to understand it, it should have been a `def`.

> **Lisp connection.** `lambda` is a Lisp word. In Scheme:
>
> ```scheme
> (lambda (x) (* x x))
>
> ((lambda (x) (* x x)) 4)               ; 16
>
> (define (square x) (* x x))
> (define square (lambda (x) (* x x)))   ; the same
> ```
>
> In Scheme the first `define` of `square` is an abbreviation of the second
> one. A procedure is made by `lambda`, and `define` only gives it a name.
> The word is the Greek letter λ. It comes from the λ-calculus, a notation
> for functions that the logician Alonzo Church introduced in the 1930s.
> Lisp took the word from there in 1958, and Python took it from Lisp.

#### Try it now [Core live] — read lambda expressions (5 minutes)

Write down the value of each expression, then check in the interpreter.

```python
(lambda x: x + 1)(5)
(lambda a, b: a if a > b else b)(3, 8)
summation(3, lambda k: k * k * k)
apply_twice(lambda x: 10 * x, 7)
(lambda: 42)()
(lambda f: f(f(2)))(square)
```

<details>
<summary>Reveal solution</summary>

```python
>>> (lambda x: x + 1)(5)
6
>>> (lambda a, b: a if a > b else b)(3, 8)
8
>>> summation(3, lambda k: k * k * k)
36
>>> apply_twice(lambda x: 10 * x, 7)
700
>>> (lambda: 42)()
42
>>> (lambda f: f(f(2)))(square)
16
```

The second lambda expression returns the larger of its two arguments. The
third line is 1 + 8 + 27. In the fourth, 7 is multiplied by 10 twice. The
fifth function has no parameters, so it is called with no arguments. In the
last line the *argument* is a function: `f` is `square`, and
`square(square(2))` is 16.

</details>

### 5. One step further: `product` and `accumulate`

A sum is not the only way to combine terms. Here is the same pattern for
products:

```python
def product(n, term):
    """Return term(1) * term(2) * ... * term(n).

    >>> product(5, identity)
    120
    """
    if n == 0:
        return 1
    return term(n) * product(n - 1, term)
```

```python
>>> product(5, identity)
120
>>> product(3, lambda k: 2 * k)
48
```

`product(n, identity)` is the factorial of `n`. Now compare `product` with
`summation`. Again two functions have the same shape. They differ in two
places: the value of the base case (0 or 1), and the operation that combines
a term with the rest (`+` or `*`). Last week's note ended with this
observation about `sum_to`, `factorial`, and `power`.

To turn the operation into a parameter, it must be a value. The operator `*`
is not a value: it cannot be passed to a function. The function `mul` can.
This is the reason why Week 1 introduced `add` and `mul`.

```python
from operator import add, mul

def accumulate(combiner, base, n, term):
    """Combine term(1), term(2), ..., term(n) with combiner, starting from base.

    >>> accumulate(add, 0, 4, square)
    30
    >>> accumulate(mul, 1, 5, identity)
    120
    """
    if n == 0:
        return base
    return combiner(term(n), accumulate(combiner, base, n - 1, term))
```

<!-- figure: eval
setup: from operator import add, mul
function: identity
function: square
function: accumulate
expand: yes
expr: accumulate(mul, 1, 4, identity)
expr: accumulate(add, 0, 3, square)
-->

The three functions that last week's note compared are three calls of
`accumulate`:

```python
def sum_to(n):
    return accumulate(add, 0, n, identity)

def factorial(n):
    return accumulate(mul, 1, n, identity)

def power(b, n):
    return accumulate(mul, 1, n, lambda k: b)
```

```python
>>> sum_to(100)
5050
>>> factorial(5)
120
>>> power(2, 10)
1024
```

In `power` every term is `b`: the function `lambda k: b` ignores its
argument. Look at that lambda expression once more. Its body uses the name
`b`, which is neither its own parameter nor a global name. It is a parameter
of `power`, the function around it. This works, and Hour 2 explains why.

Any function of two arguments can be the combiner. With `max`, the terms are
not added or multiplied. The largest one is chosen:

```python
>>> accumulate(max, 0, 9, lambda k: k * (10 - k))
25
```

The terms are 9, 16, 21, 24, 25, 24, 21, 16, 9.

We have climbed three levels:

| Level | Function | What it says |
|---|---|---|
| 1 | `sum_squares(n)` | add the squares up to `n` |
| 2 | `summation(n, term)` | add any terms |
| 3 | `accumulate(combiner, base, n, term)` | combine any terms in any way |

Higher is not always better. Every parameter is one more thing to
understand at each call: `summation(n, square)` is easier to read than
`accumulate(add, 0, n, square)`. A good habit is to write the general
function once, and to give the special cases that you use often a name of
their own, as we did for `sum_to`, `factorial`, and `power`.

#### Try it now [Core live] — use `accumulate` (7 minutes)

Define both functions with one call of `accumulate` each.

- `count_multiples(n, d)` returns how many of the integers from 1 to `n` are
  multiples of `d`. Counting is adding: add 1 for every multiple, and 0 for
  every other number.
- `smallest_term(n, term)` returns the smallest of `term(1)`, ..., `term(n)`,
  for `n` at least 1. Think about the base value: `min` has no number that
  plays the part that 0 plays for a sum.

<details>
<summary>Reveal solution</summary>

```python
def count_multiples(n, d):
    """Return how many of the integers 1, 2, ..., n are multiples of d.

    >>> count_multiples(20, 3)
    6
    >>> count_multiples(10, 11)
    0
    >>> count_multiples(10, 1)
    10
    """
    return accumulate(add, 0, n, lambda k: 1 if k % d == 0 else 0)

def smallest_term(n, term):
    """Return the smallest of term(1), ..., term(n), for n >= 1.

    >>> smallest_term(5, lambda k: (k - 3) * (k - 3))
    0
    >>> smallest_term(4, lambda k: 10 - k)
    6
    >>> smallest_term(1, lambda k: 7)
    7
    """
    return accumulate(min, term(1), n, term)
```

In `count_multiples` the choice between 1 and 0 is a conditional expression,
because the body of a lambda expression must be an expression. For
`smallest_term` the base value is one of the terms themselves. Then the
base cannot be smaller than every term, and `term(1)` is compared with
itself once, which does no harm.

</details>

### 6. One place to improve

`summation` is a recursive function, so it has the weakness that section 10
of last week's note described: Python keeps a frame for every call.

```python
>>> summation(5000, identity)
Traceback (most recent call last):
  ...
RecursionError: maximum recursion depth exceeded
```

A long sum needs a loop. Because the pattern is written in one place, it is
repaired in one place:

```python
def summation(n, term):
    """Return term(1) + term(2) + ... + term(n).

    >>> summation(4, square)
    30
    """
    total, k = 0, 1
    while k <= n:
        total, k = total + term(k), k + 1
    return total
```

```python
>>> summation(5000, identity)
12502500
>>> summation(1000000, pi_term)
3.141592153589902
>>> sum_odds(1000)
1000000
>>> harmonic(4)
2.083333333333333
```

`sum_odds` and `harmonic` were not changed, and they now work for long sums.
They never depended on *how* `summation` adds. They depend only on *what* it
returns. This is the second benefit of writing a pattern as a function. The
first was that the idea gets a name. The second is that there is one place
to improve, and every user of the function gains from the improvement.

With a million terms, the sum for π is right to six decimal places. The
loop computes the terms in the same order as the recursion did, so the
results for short sums are the same as before.

---
## Hour 2 — Functions that make functions

### 7. A definition inside a definition

`summation(n, term)` calls `term` with one argument, the index. What if a
term needs a second number? Take the sum of the `p`-th powers,
1ᵖ + 2ᵖ + ... + `n`ᵖ. Its term is `k ** p`. The index `k` comes from
`summation`, but who tells the term function what `p` is?

The answer is to define the term function in a place where `p` is known:
inside the function that has `p` as a parameter.

```python
def sum_powers(n, p):
    """Return 1**p + 2**p + ... + n**p.

    >>> sum_powers(4, 2)
    30
    """
    def term(k):
        return k ** p
    return summation(n, term)
```

```python
>>> sum_powers(4, 1)
10
>>> sum_powers(4, 2)
30
>>> sum_powers(3, 3)
36
```

A `def` statement in the body of another function is a **nested
definition**. Two things are true of it.

- **It is a statement of the body, so it is executed when the outer function
  is called.** Each call of `sum_powers` creates a new function and binds
  the name `term` to it in the local frame of that call. `term` is a local
  name, like `n` and `p`. Outside `sum_powers` it does not exist.
- **The inner function may use the names of the outer function.** The body
  of `term` uses `p`, a parameter of `sum_powers`.

The lambda expression in `power` in section 5 did the same thing. A lambda
expression in the body of a function is a nested definition without a name,
and `sum_powers` could also be written with one: its body would be
`return summation(n, lambda k: k ** p)`.

The second fact needs an explanation. When `term(3)` is being computed, the
call to `sum_powers` is not the call that is running. The call that is
running is `summation`, and after it `term`. How does Python find `p`?

### 8. Frames have parents

In Week 1 the rule for names was: look in the local frame, then in the
global frame. For `term` this rule fails. The local frame of `term(3)` holds
only `k`. The global frame holds `summation` and `sum_powers`, but no `p`.
The binding of `p` is in the frame of the call `sum_powers(4, 3)`.

The full rule has three parts.

> **The environment rule**
>
> 1. **Every function has a parent:** the frame in which it was created,
>    that is, the frame in which its `def` statement or lambda expression
>    was executed. A function defined at the top level has the global frame
>    as its parent.
> 2. **Every frame of a call has a parent:** the parent of the function that
>    was called.
> 3. **To find the value of a name,** look in the current frame. If the name
>    is not bound there, look in the parent of that frame, then in the
>    parent of the parent, and so on, up to the global frame.

The chain of frames from the current frame to the global frame is called
the **environment** of the call. The old rule is the special case in which
every function is defined at the top level: then every chain has two frames.

Here is the environment while `sum_powers(2, 3)` computes its first term.
The frames of calls are numbered in the order in which they are created.

```text
Global frame
    summation   →  function summation(n, term)  [parent=Global]
    sum_powers  →  function sum_powers(n, p)    [parent=Global]

f1: sum_powers(2, 3)  [parent=Global]
    n     →  2
    p     →  3
    term  →  function term(k)  [parent=f1]

f2: summation(2, term)  [parent=Global]
    n      →  2
    term   →  function term(k)  [parent=f1]
    total  →  0
    k      →  1

f3: term(1)  [parent=f1]
    k  →  1
```

To evaluate `k ** p` in the frame f3, Python finds `k` in f3. It does not
find `p` there, so it looks in the parent, f1, and finds 3. A picture of
this kind is called an **environment diagram**.

<!-- figure: trace
view: frames
function: summation
function: sum_powers
run: print(sum_powers(2, 3))
-->

**The parent is the place where the function was defined, not the place
where it was called.** `term` is called by `summation`, in the frame f2. But
f2 is not in the environment of f3: the parent of f3 is f1. This is
important. `summation` has local names of its own, `n`, `term`, `total`, and
`k`. If the function that we pass could see them, a change of a name inside
`summation` could break `sum_powers`. The rule protects both sides. A small
experiment shows it:

```python
n = 100

def show_n():
    return n

def caller():
    n = 5
    return show_n()
```

```python
>>> caller()
100
```

`show_n` was defined at the top level, so its parent is the global frame,
where `n` is 100. It was *called* from a frame in which `n` is 5, and that
does not matter. This rule is called **lexical scoping**: to see which
binding a name refers to, look at the text of the program, outward from the
place where the function is written. You never have to know who calls it.

Nested definitions have two benefits.

- **The helper is local.** `term` is a name of `sum_powers` alone. The
  global frame is not filled with helpers, and another function may have a
  `term` of its own.
- **The helper sees the names around it.** `p` does not have to be passed
  along.

> **Lisp connection.** SICP introduces nested definitions in section 1.1.8,
> with the square root program that we wrote in Week 3. There, `improve`
> and `good_enough` were global, and `x` was handed to both in every call.
> SICP moves them inside `sqrt` and calls the result *block structure*:
>
> ```scheme
> (define (sqrt x)
>   (define (good-enough? guess)
>     (< (abs (- (square guess) x)) 0.001))
>   (define (improve guess)
>     (average guess (/ x guess)))
>   (define (sqrt-iter guess)
>     (if (good-enough? guess)
>         guess
>         (sqrt-iter (improve guess))))
>   (sqrt-iter 1.0))
> ```
>
> In the inner procedures `x` is not a parameter. SICP calls it a *free
> variable* of these procedures: it gets its value from the procedure in
> which they are defined. Scheme was the first Lisp with lexical scoping.
> The same program in Python is in the examples of this week.

> **Supporting.** After the global frame Python looks in one more place: the
> built-in names, such as `abs` and `max`. This explains an accident from
> Week 1. After `max = 7`, the name `max` is bound in the global frame, the
> search stops there, and the built-in function is hidden.

### 9. Functions as return values

A function that is created inside a call does not have to stay there. It is
a value, so it can be returned.

```python
def make_adder(n):
    """Return a function that adds n to its argument.

    >>> add_three = make_adder(3)
    >>> add_three(4)
    7
    """
    def adder(k):
        return k + n
    return adder
```

```python
>>> add_three = make_adder(3)
>>> add_three(4)
7
>>> add_three(10)
13
>>> add_ten = make_adder(10)
>>> add_ten(4)
14
>>> make_adder(100)(1)
101
```

Read this slowly.

- `return adder` has no parentheses. It returns the function, not the
  result of a call.
- `make_adder(3)` is a call whose value is a function. We bind the name
  `add_three` to it and call it like any other function.
- In `make_adder(100)(1)` the operator of the call expression is itself a
  call expression. Python evaluates the operator `make_adder(100)`, which
  gives a function, and applies that function to 1.
- `add_three` and `add_ten` are two different functions. They come from the
  same `def` statement, executed in two different calls of `make_adder`. So
  they have different parents: one has a parent frame in which `n` is 3, the
  other one in which `n` is 10.

```text
Global frame
    make_adder  →  function make_adder(n)  [parent=Global]
    add_three   →  function adder(k)  [parent=f1]
    add_ten     →  function adder(k)  [parent=f2]

f1: make_adder(3)  [parent=Global]          (returned)
    n      →  3
    adder  →  function adder(k)  [parent=f1]

f2: make_adder(10)  [parent=Global]         (returned)
    n      →  10
    adder  →  function adder(k)  [parent=f2]

f3: adder(4)  [parent=f1]
    k  →  4
```

<!-- figure: trace
view: frames
function: make_adder
program:
    add_three = make_adder(3)
    add_ten = make_adder(10)
    print(add_three(4) + add_ten(4))
-->

Something in this picture is new. The call `make_adder(3)` has returned, and
its frame f1 is still there. Week 1 said that a local frame is no longer
needed after the return. That was true as long as no function was created
in the frame. Here the function `adder` has f1 as its parent. As long as
that function can be called, it may need `n`, so the frame is kept.

A function together with the environment in which it was created is called
a **closure**. `add_three` is a closure: it carries `n` with it. Our
closures only *read* the names of the enclosing function. An assignment
inside the inner function would create a new local name there. Changing a
name of the enclosing function needs a statement that we meet in Week 10.

With a lambda expression, `make_adder` is one line:

```python
def make_adder(n):
    """Return a function that adds n to its argument.

    >>> make_adder(3)(4)
    7
    """
    return lambda k: k + n
```

In this form the substitution model can show what happens. Applying
`make_adder` to 3 puts 3 in place of `n` in the body, and the body is a
lambda expression:

<!-- figure: eval
function: make_adder
expand: yes
expr: make_adder(3)(4)
expr: make_adder(1)(make_adder(2)(3))
-->

The two models tell the same story in different words. In the substitution
model, `n` is replaced by 3 when the function is made. In the environment
model, the function remembers the frame in which `n` is 3. As long as no
name is ever rebound, the two always agree.

#### Try it now [Core live] — functions that return functions (8 minutes)

Define two functions. Each of them returns a function.

- `make_multiplier(m)` returns a function that multiplies its argument by
  `m`.
- `divisible_by(d)` returns a predicate: a function that takes `n` and
  returns whether `n` is divisible by `d`.

Write one of them with a nested `def` and the other one with `lambda`.

<details>
<summary>Reveal solution</summary>

```python
def make_multiplier(m):
    """Return a function that multiplies its argument by m.

    >>> triple = make_multiplier(3)
    >>> triple(14)
    42
    >>> make_multiplier(10)(7)
    70
    """
    return lambda x: m * x

def divisible_by(d):
    """Return a predicate that tells whether its argument is divisible by d.

    >>> is_even = divisible_by(2)
    >>> is_even(10)
    True
    >>> is_even(7)
    False
    >>> divisible_by(7)(2027)
    False
    """
    def test(n):
        return n % d == 0
    return test
```

`divisible_by(2)`, `divisible_by(3)`, and `divisible_by(7)` are three
predicates from one definition. Without closures, each of them would need a
`def` of its own.

</details>

### 10. Combining functions: `compose`

Numbers are combined with `+` and `*` to make new numbers. Functions can be
combined to make new functions. The most important combination applies one
function to the result of another:

```python
def compose(f, g):
    """Return the function that maps x to f(g(x)).

    >>> compose(square, successor)(5)
    36
    """
    return lambda x: f(g(x))
```

```python
>>> square_of_successor = compose(square, successor)
>>> square_of_successor(5)
36
>>> compose(successor, square)(5)
26
```

`compose(f, g)` is read "`f` after `g`": the function on the right is
applied first. The order matters, as the two results show.

<!-- figure: eval
function: square
function: successor
function: compose
expand: yes
expr: compose(square, successor)(5)
expr: compose(successor, square)(5)
-->

> **Lisp connection.** SICP asks for this procedure in Exercise 1.42:
>
> ```scheme
> (define (compose f g)
>   (lambda (x) (f (g x))))
>
> ((compose square inc) 6)        ; 49
> ```
>
> The Python version is the same definition, word for word.

A function composed with itself applies it twice:

```python
def twice(f):
    """Return the function that applies f two times.

    >>> twice(square)(3)
    81
    """
    return compose(f, f)
```

```python
>>> twice(square)(3)
81
>>> twice(successor)(0)
2
>>> twice(twice(successor))(0)
4
```

Compare `twice` with `apply_twice` of section 2. `apply_twice(square, 3)`
computes a number at once. `twice(square)` is a function. It can be named,
passed to another function, or put into `twice` again, as the last line
does: `twice(twice(successor))` is a function that calls `successor` four
times.

#### Try it now [Core live] — apply a function n times (8 minutes)

Define `repeated(f, n)`. It returns the function that applies `f` to its
argument `n` times, for a non-negative integer `n`. Applying a function
zero times changes nothing, so `repeated(f, 0)` is `identity`.

Use recursion and `compose`: applying `f` `n` times is applying `f` after
applying it `n` − 1 times.

<details>
<summary>Reveal solution</summary>

```python
def repeated(f, n):
    """Return the function that applies f n times.

    >>> repeated(square, 2)(5)
    625
    >>> repeated(successor, 10)(0)
    10
    >>> repeated(square, 0)(7)
    7
    >>> repeated(lambda x: 2 * x, 10)(1)
    1024
    """
    if n == 0:
        return identity
    return compose(f, repeated(f, n - 1))
```

This is a recursive function whose *value* is a function. The call
`repeated(successor, 10)` builds a function out of ten compositions, and
no addition happens until that function is given a number.

`repeated` is the procedure of SICP Exercise 1.43. A version with a loop is
in the examples of this week.

</details>

### 11. One argument at a time: currying

`make_adder(3)(4)` and `add(3, 4)` compute the same number. The first takes
its two arguments one at a time, the second takes both at once. Every
function of two arguments can be changed into the first form:

```python
def curry2(f):
    """Return the function g for which g(x)(y) is f(x, y).

    >>> curry2(pow)(2)(10)
    1024
    """
    return lambda x: lambda y: f(x, y)
```

```python
>>> curry2(add)(3)(4)
7
>>> power_of_two = curry2(pow)(2)
>>> power_of_two(10)
1024
>>> summation(4, power_of_two)
30
```

The body of `curry2` is a lambda expression whose body is another lambda
expression: `lambda x: (lambda y: f(x, y))`. This change of form is called
**currying**, after the logician Haskell Curry. It is useful when a
function such as `summation` expects a function of one argument and we have
a function of two: we fix the first argument and pass the rest. The last
line of the session is 2 + 4 + 8 + 16.

**Reading a chain of calls.** `curry2(add)(3)(4)` has three pairs of
parentheses, so it makes three calls, from left to right. Each call has a
value, and the next pair of parentheses is applied to that value:

```text
curry2(add)(3)(4)
(lambda x: lambda y: add(x, y))(3)(4)   curry2(add) is a function
(lambda y: add(3, y))(4)                applied to 3: again a function
add(3, 4)                               applied to 4: a number
7
```

<!-- figure: eval
setup: from operator import add
function: square
function: successor
function: make_adder
function: compose
function: twice
function: curry2
expand: yes
expr: curry2(add)(3)(4)
expr: curry2(add)(3)
error: curry2(add)(3)(4)(5)
-->

The figure has two more expressions. `curry2(add)(3)` has one pair of
parentheses too few: its value is a function, which the interpreter displays
as `<function ...>`. `curry2(add)(3)(4)(5)` has one pair too many: it tries
to apply the number 7, and stops with `'int' object is not callable`. So
before each pair of parentheses, ask: is the thing in front of it a function
or a number?

#### Try it now [Core live] — predict five values (6 minutes)

Write down the value of each expression, then check. To see the steps of
one of them, type it into the box **Try another expression** of the figure
above.

```python
make_adder(1)(make_adder(2)(3))
compose(make_adder(3), square)(4)
twice(twice(square))(2)
curry2(max)(3)(8)
twice(twice)(successor)(0)
```

<details>
<summary>Reveal solution</summary>

```python
>>> make_adder(1)(make_adder(2)(3))
6
>>> compose(make_adder(3), square)(4)
19
>>> twice(twice(square))(2)
65536
>>> curry2(max)(3)(8)
8
>>> twice(twice)(successor)(0)
4
```

In the first line the operand `make_adder(2)(3)` is 5, and 1 is added to
it. In the second line `square` is applied first: 16 + 3. The third line
squares four times: 2, 4, 16, 256, 65536. The fourth is `max(3, 8)`.

The last line is the hard one. Read it from the left, one pair of
parentheses at a time:

```text
twice(twice)(successor)(0)
compose(twice, twice)(successor)(0)    twice(f) is compose(f, f)
twice(twice(successor))(0)             compose(f, g)(x) is f(g(x))
4                                      as section 10 showed
```

</details>

---
## Hour 3 — Functions as general methods

In the first two hours a function argument was a small part of a
computation: a term, a combiner. In this hour the function argument is the
*problem itself*, and the higher-order function is a *method* that solves
every problem of one kind.

### 12. Fixed points

A number `x` is a **fixed point** of a function `f` if `f(x)` equals `x`:
applying the function does not move it. The function `square` has two fixed
points, 0 and 1. The function that maps `x` to `x / 2 + 1` has one, the
number 2, because 2 / 2 + 1 is 2.

For some functions a fixed point can be *found* by a very simple method:
start with a guess and apply the function again and again.

| Guess `x` | `x / 2 + 1` |
|---|---|
| 10 | 6 |
| 6 | 4 |
| 4 | 3 |
| 3 | 2.5 |
| 2.5 | 2.25 |
| 2.25 | 2.125 |

The values come closer and closer to 2. We stop when one more application
changes the value by very little. This is the converging loop of Week 3,
with one difference: the function is a parameter.

```python
def fixed_point(f, guess):
    """Return a number x for which f(x) is very close to x.

    >>> round(fixed_point(lambda x: x / 2 + 1, 10.0), 3)
    2.0
    """
    next_guess = f(guess)
    while abs(next_guess - guess) >= 0.00001:
        guess, next_guess = next_guess, f(next_guess)
    return next_guess
```

```python
>>> fixed_point(lambda x: x / 2 + 1, 10.0)
2.0000076293945312
```

`fixed_point` knows nothing about the function that it is given. So it can
answer questions that have nothing to do with halving. Set a calculator to
radians, type 1, and press the cosine key again and again. The display
settles at a number that the cosine no longer changes:

```python
from math import cos
```

```python
>>> fixed_point(cos, 1.0)
0.7390822985224023
>>> cos(0.7390822985224023)
0.7390870426953322
```

That number is the solution of the equation cos `x` = `x`. We solved an
equation by saying what the equation is. The method was already there.

The method does not work for every function. The square root of 2 is a
number `y` with `y` × `y` = 2, that is, with `y` = 2 / `y`. So it is a fixed
point of the function that maps `y` to 2 / `y`. But look at what repeated
application does:

```python
>>> two_over = lambda y: 2 / y
>>> two_over(1.0)
2.0
>>> two_over(2.0)
1.0
```

The guesses jump between 1 and 2 forever, and `fixed_point` would never
return. Section 14 repairs this. First, a small improvement of
`fixed_point` itself.

### 13. Default argument values

The tolerance 0.00001 is written inside `fixed_point`. Sometimes a rough
answer is enough, and sometimes we want more digits. The tolerance should be
a parameter. But then every call would have to pass it, also the many calls
that are happy with 0.00001. A **default value** solves this:

```python
def fixed_point(f, guess, tolerance=0.00001):
    """Return a number x for which f(x) differs from x by less than tolerance.

    >>> round(fixed_point(cos, 1.0), 4)
    0.7391
    """
    next_guess = f(guess)
    while abs(next_guess - guess) >= tolerance:
        guess, next_guess = next_guess, f(next_guess)
    return next_guess
```

```python
>>> fixed_point(cos, 1.0)
0.7390822985224023
>>> fixed_point(cos, 1.0, 0.01)
0.7356047404363473
>>> fixed_point(cos, 1.0, tolerance=0.01)
0.7356047404363473
```

- In the `def` line, `tolerance=0.00001` gives the parameter a default
  value. A call may leave this argument out, and then the parameter is bound
  to the default.
- A call may also pass the argument in the usual way, by its position, as
  the second call does.
- The third call passes it as a **keyword argument**: the name of the
  parameter, `=`, and the value. A keyword argument says at the place of the
  call what the number means. Compare `fixed_point(cos, 1.0, 0.01)` with
  `fixed_point(cos, 1.0, tolerance=0.01)`.
- In a `def` line the parameters with default values come last.
- By convention there are no spaces around this `=`.

The figure runs `fixed_point` with a rough tolerance, so that the table of
the loop stays short. Watch the two state variables approach each other.

<!-- figure: trace
view: table
setup: from math import cos
function: fixed_point
run: print(fixed_point(cos, 1.0, 0.01))
run: print(fixed_point(lambda x: x / 2 + 1, 10.0, 0.5))
-->

> **Supporting.** You have used default values since Week 1. `round(2.567)`
> is 3, and `round(2.567, 1)` is 2.6: the number of digits has a default.
> `print` has parameters that are passed by keyword only. `sep` is the text
> that is put between the arguments, by default one space:
>
> ```python
> >>> print(1, 2, 3)
> 1 2 3
> >>> print(1, 2, 3, sep=" + ")
> 1 + 2 + 3
> ```
>
> `end` is the text that is put after the last argument, by default the
> end of the line.

### 14. A function that improves a function: average damping

Back to the square root. The guesses for the fixed point of `y` → 2 / `y`
jumped from 1 to 2 and back. The true answer lies between the two. So let
the next guess be the *average* of the guess and the value of the function,
which moves less far. This idea is called **average damping**, and it has
nothing to do with square roots. It is an operation on functions:

```python
def average_damp(f):
    """Return the function that maps x to the average of x and f(x).

    >>> average_damp(square)(10)
    55.0
    """
    return lambda x: (x + f(x)) / 2
```

`average_damp` takes a function and returns a function.
`average_damp(square)(10)` is the average of 10 and 100.

<!-- figure: eval
function: square
function: average_damp
expand: yes
expr: average_damp(square)(10)
-->

A fixed point of `f` is also a fixed point of `average_damp(f)`: if `f(x)`
is `x`, the average of `x` and `f(x)` is `x` again. So we may search for the
fixed point of the damped function instead:

```python
def sqrt(a):
    """Return an approximation of the square root of the positive number a.

    >>> round(sqrt(2), 6)
    1.414214
    """
    return fixed_point(average_damp(lambda y: a / y), 1.0)
```

```python
>>> sqrt(2)
1.4142135623746899
>>> sqrt(9)
3.0
```

Work out what the damped function does: it maps `y` to (`y` + `a` / `y`) / 2.
That is `improve` from Week 3. The method is the same, but the program
has changed. In Week 3 the ideas of the method were mixed in one loop. Here
each idea is a value of its own:

| Idea | In the program |
|---|---|
| search for a fixed point | `fixed_point` |
| damp the function, so that the search converges | `average_damp` |
| the function whose fixed point is the square root | `lambda y: a / y` |

Each of the three can be replaced without touching the other two, and each
can be used again elsewhere.

> **Lisp connection.** This is the formulation of SICP section 1.3.4:
>
> ```scheme
> (define (average-damp f)
>   (lambda (x) (average x (f x))))
>
> (define (sqrt x)
>   (fixed-point (average-damp (lambda (y) (/ x y)))
>                1.0))
> ```
>
> SICP stresses the same point: the formulation shows the three ideas of
> the method separately. As programmers, it says, we should look for the
> abstractions that lie under our programs, build on them, and generalise
> them.

#### Try it now [Core live] — two fixed points (8 minutes)

Use `fixed_point`, and `average_damp` where it is needed. Start every search
at 1.0.

- The golden ratio φ is the positive number with φ = 1 + 1/φ. Define
  `golden_ratio()`, a function without parameters that returns an
  approximation of it.
- The cube root of `a` is a number `y` with `y` = `a` / `y`². Define
  `cube_root(a)` for a positive number `a`. Without damping the search does
  not converge.

<details>
<summary>Reveal solution</summary>

```python
def golden_ratio():
    """Return an approximation of the golden ratio.

    >>> round(golden_ratio(), 4)
    1.618
    """
    return fixed_point(lambda x: 1 + 1 / x, 1.0)

def cube_root(a):
    """Return an approximation of the cube root of the positive number a.

    >>> round(cube_root(27), 3)
    3.0
    >>> round(cube_root(1000), 3)
    10.0
    >>> round(cube_root(2), 3)
    1.26
    """
    return fixed_point(average_damp(lambda y: a / (y * y)), 1.0)
```

The golden ratio is a fixed point by its definition, and the search
converges without damping. For the cube root, only the lambda expression
differs from `sqrt`: the search and the damping are used again as they are.

</details>

### 15. Newton's method

Many problems ask for a **zero** of a function `g`: a number `x` with
`g(x)` = 0. The square root of 2 is a zero of `y` × `y` − 2. Newton's method
finds zeros, and it needs the *derivative* of `g`.

The derivative of `g` at `x` is the slope of the graph of `g` at `x`. It is
approximately the change of `g` over a small step `dx`, divided by the step:

```python
def deriv(g, dx=0.00001):
    """Return a function that approximates the derivative of g.

    >>> round(deriv(square)(3), 3)
    6.0
    """
    return lambda x: (g(x + dx) - g(x)) / dx
```

```python
>>> deriv(cube)(5)
75.00014999664018
>>> deriv(square)(3)
6.000009999951316
```

`deriv` takes a function and returns a function, as `average_damp` does.
`deriv(cube)` is a function that is very close to the function `x` → 3`x`²,
the exact derivative of the cube, whose value at 5 is 75.

Newton's method says: if `x` is a guess for a zero of `g`, then
`x` − `g(x)` / `Dg(x)` is a better guess, where `Dg` is the derivative of
`g`. So a zero of `g` is a fixed point of the function that maps `x` to
`x` − `g(x)` / `Dg(x)`. Every part of this sentence is a function that we
have:

```python
def newton_transform(g):
    """Return the function whose fixed points are the zeros of g."""
    return lambda x: x - g(x) / deriv(g)(x)

def newtons_method(g, guess):
    """Return an approximate zero of g: a number x with g(x) close to 0.

    >>> round(newtons_method(lambda y: y * y - 2, 1.0), 6)
    1.414214
    """
    return fixed_point(newton_transform(g), guess)
```

```python
>>> newtons_method(lambda y: y * y - 2, 1.0)
1.4142135623822438
>>> newtons_method(lambda x: cos(x) - x, 1.0)
0.7390851332151611
>>> newtons_method(lambda x: x * x * x - 2 * x - 5, 2.0)
2.094551481542328
```

Three equations were solved by writing three lambda expressions. The last
one, `x`³ − 2`x` − 5 = 0, is the example with which Newton himself explained
his method.

The second line solves cos `x` = `x` again. In section 12, `fixed_point`
applied `cos` 29 times and got five correct decimal places. Newton's method
takes 4 steps and gets fifteen. A better method was put in, and the
description of the problem stayed one lambda expression.

> **Supporting.** Why is `x` − `g(x)` / `Dg(x)` a better guess? Draw the
> tangent to the graph of `g` at the point above `x`. The tangent is a
> straight line with the slope `Dg(x)`, and it meets the horizontal axis at
> `x` − `g(x)` / `Dg(x)`. Near a zero the graph and its tangent are close
> together, so the zero of the tangent is close to the zero of `g`.
>
> For `g(y)` = `y`² − `a` the derivative is 2`y`, and
> `y` − (`y`² − `a`) / 2`y` equals (`y` + `a` / `y`) / 2. Newton's method and
> the damped fixed point of section 14 arrive at the same formula. This is
> why Week 3 called it Newton's method.
>
> Newton's method does not always converge. It needs a first guess that is
> near enough to a zero, and a graph that is not flat there.

#### Try it now [Core live] — number or function? (4 minutes)

Do not run anything. For each expression, say whether its value is a number
or a function. If it is a function, say what the function takes and what it
returns.

```python
deriv(square)
deriv(square)(3)
newton_transform(cube)
fixed_point(cos, 1.0)
average_damp(cos)
compose(deriv, average_damp)
compose(deriv, average_damp)(cos)(0.0)
```

<details>
<summary>Reveal solution</summary>

| Expression | Value |
|---|---|
| `deriv(square)` | a function: number → number |
| `deriv(square)(3)` | a number, about 6 |
| `newton_transform(cube)` | a function: number → number |
| `fixed_point(cos, 1.0)` | a number, about 0.739 |
| `average_damp(cos)` | a function: number → number |
| `compose(deriv, average_damp)` | a function: function → function |
| `compose(deriv, average_damp)(cos)(0.0)` | a number |

The sixth expression composes two functions that work on functions. Its
value takes a function, damps it, and returns the derivative of the damped
function. Asking "number or function?" for every part of an expression is
the best way to read a program of this week. It is also the best way to
find the mistake when Python says that an object is not callable.

</details>

### 16. Functions are first-class values

Look back at what a function was allowed to do this week.

| A function can be | Example of this week |
|---|---|
| bound to a name | `add_three = make_adder(3)` |
| passed as an argument | `summation(4, square)` |
| returned as the value of a call | `return adder` |
| created where it is needed, without a name | `lambda k: 2 * k - 1` |

Values that may be named, passed, and returned without restriction are
called **first-class** values. In Python, functions are first-class, as
numbers are. This is not true of every language, and it is the reason why
this lecture was possible: patterns such as `summation`, functions made to
order such as `make_adder(3)`, operations on functions such as `compose`,
and general methods such as `fixed_point` all depend on it.

There is a price. A program built from these tools is short, but each line
does more, and a value may be a function where you expected a number. Two
habits help. Ask "number or function?" for every part of an expression.
And when a result surprises you, trace: use the substitution model for
functions made by `lambda`, and an environment diagram, with the parent of
every frame, for functions made by a nested `def`.

> **Lisp connection.** How far can functions go? In the λ-calculus of
> Alonzo Church there is nothing else: no numbers, only functions. A number
> is then *represented* by a function. The number `n` is the function that
> takes `f` and returns `f` applied `n` times, which is our `repeated` in
> curried form. SICP presents these *Church numerals* in Exercise 2.6:
>
> ```scheme
> (define zero (lambda (f) (lambda (x) x)))
>
> (define (add-1 n)
>   (lambda (f) (lambda (x) (f ((n f) x)))))
> ```
>
> Practice problem 15 builds addition, multiplication, and powers for these
> numbers in Python. Nobody computes this way. The point is that functions
> alone are enough to build everything else. Next week shows a second
> example of the same idea, with data.

---

## Summary

- A **higher-order function** takes a function as an argument or returns a
  function. `square` is a function, and `square(3)` is a number: pass the
  first, not the second.
- When several functions have the same shape, write the shape once and make
  the part that varies a parameter. If that part is a computation, the
  parameter is a function: `summation(n, term)`,
  `accumulate(combiner, base, n, term)`.
- A **lambda expression**, `lambda x: x * x`, is an expression whose value
  is a function. Its body is one expression. Use it for short functions
  that are needed once; use `def` for the rest.
- A `def` inside a function is a **nested definition**. The inner function
  can use the names of the outer one.
- **Every function has a parent**, the frame in which it was created. The
  frame of a call has the parent of the function that was called. A name is
  looked up in the current frame, then in its parent, and so on to the
  global frame. The parent is where the function was *defined*, not where it
  was called: **lexical scoping**.
- A function that is returned keeps its parent frame. A function with the
  environment in which it was created is a **closure**. Our closures only
  read the names of the enclosing function.
- `compose(f, g)` applies `g` first. `repeated(f, n)` applies `f` `n` times.
  **Currying** turns `f(x, y)` into `g(x)(y)`.
- A **general method** takes the problem as a function: `fixed_point`
  searches for an `x` with `f(x)` = `x`, `average_damp` makes a search
  converge, `deriv` approximates a derivative, and `newtons_method` finds a
  zero.
- A parameter may have a **default value**, `tolerance=0.00001`. A call may
  leave that argument out, or pass it as a **keyword argument**.
- Functions are **first-class** values in Python: they can be named,
  passed, returned, and created without a name.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
double = lambda x: 2 * x
pick = lambda a, b: a if a > b else b

print(double(pick(3, 7)), (lambda x: x * x)(double(2)))
```

**2.**

```python
x = 100

def f(x):
    def g(y):
        return x + y
    return g

h = f(1)
print(h(10), f(5)(5))
```

**3.**

```python
def compose(f, g):
    return lambda x: f(g(x))

inc = lambda x: x + 1
dbl = lambda x: x * 2

print(compose(inc, dbl)(5), compose(dbl, inc)(5), compose(dbl, dbl)(5))
```

**4.**

```python
def repeated(f, n):
    if n == 0:
        return lambda x: x
    return lambda x: f(repeated(f, n - 1)(x))

print(repeated(lambda x: x * 3, 4)(1), repeated(lambda x: x - 1, 0)(8))
```

**5.**

```python
def scale(x, factor=10):
    return x * factor

def make_scaler(factor=2):
    return lambda x: scale(x, factor)

print(scale(3), scale(3, 2), make_scaler()(3), make_scaler(factor=5)(3))
```

**6.**

```python
def outer(a):
    inner = lambda a: a * 2
    return inner(a + 1) + a

print(outer(5))
```

**7.**

```python
def make_printer(label):
    print("making", label)
    def show(x):
        print(label, x)
        return x
    return show

p = make_printer("a")
print(p(1) + p(2))
```

<details>
<summary>Reveal answers</summary>

The last line of each of the first six items displays:

```python
>>> print(double(pick(3, 7)), (lambda x: x * x)(double(2)))
14 16
>>> print(h(10), f(5)(5))
11 10
>>> print(compose(inc, dbl)(5), compose(dbl, inc)(5), compose(dbl, dbl)(5))
11 12 20
>>> print(repeated(lambda x: x * 3, 4)(1), repeated(lambda x: x - 1, 0)(8))
81 8
>>> print(scale(3), scale(3, 2), make_scaler()(3), make_scaler(factor=5)(3))
30 6 6 15
>>> print(outer(5))
17
```

- Item 1: `pick` returns the larger argument, 7. In the second part the
  operand `double(2)` is evaluated first, and 4 is squared.
- Item 2: the parent of `g` is the frame of the call to `f`, in which `x` is
  1 for `h`, and 5 in `f(5)`. The global `x`, 100, is never reached.
- Item 3: the function on the right is applied first: 5 × 2 + 1,
  (5 + 1) × 2, and 5 × 2 × 2.
- Item 4: this `repeated` has no `compose`; it builds the same function with
  a lambda expression. Multiplying 1 by 3 four times gives 81. Zero
  applications return the argument unchanged.
- Item 5: `scale(3)` uses the default 10. `make_scaler()` uses its default
  2, and the function that it returns passes 2 to `scale`, so the default
  of `scale` is not used there.
- Item 6: the parameter `a` of the lambda expression hides the `a` of
  `outer` inside the lambda body only. `inner(6)` is 12, and the `a` that is
  added afterwards is the 5 of `outer`.

```python
>>> p = make_printer("a")
making a
>>> print(p(1) + p(2))
a 1
a 2
3
```

Item 7: `making a` is printed once, when `make_printer` is called. Calling
`p` does not run the body of `make_printer` again. It runs the body of
`show`, which finds `label` in its parent frame. Both operands of `+` are
evaluated, each one printing a line, before `print` displays the sum.

</details>

---

## Looking ahead

Exam 3, this week, covers the recursion of Week 4. Higher-order functions
are examined in Exam 4, next week. So far every value in our programs was a
number, a boolean, a string, or a function. Next week begins Part III,
**abstraction with data**. We glue two values together into a pair, build
rational numbers from pairs, and separate the use of data from its
representation with constructors and selectors. A closure will return in an
unexpected part: a pair can be made of nothing but functions.
