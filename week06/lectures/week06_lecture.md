# Week 6 Lecture Notes — Data Abstraction

> Part III · Abstraction with Data · Reading: *SICP* 2.1; *Composing
> Programs*, second edition, 2.2

---

## Student route

- **Core:** glue two values together with `pair`, `first`, and `rest`; write
  the constructor and the selectors of a data type; write the operations of
  the type with the constructor and the selectors only; find the code that
  breaks an abstraction barrier.
- **Practice:** work through the [Week 6 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–14 are Intermediate, like Problem 3; and
  problems 15–16 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–16 when you can. Problems 17 and 18 do not
  ask for a function from a specification. In problem 17 you write the tests
  that tell a right function from wrong ones (Standard). In problem 18 you
  read a function that does not say what it computes, and you write it again
  in another way (Intermediate). The [examples](../examples/) are complete
  programs that you can run and change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions:
  [Greatest Common Divisor](../../week03/practice/README.md#p08-greatest-common-divisor)
  (Week 3, problem 8: Euclid's algorithm as a loop) and
  [Hailstone Length](../../week04/practice/README.md#p07-hailstone-length)
  (Week 4, problem 7: a recursion with two recursive cases). On the website,
  **Start over** gives the empty starter back.
- **Supporting ideas:** the two formulas for parallel resistors and the
  history of the names `car` and `cdr` matter less this week than
  constructors, selectors, and barriers.
- **Lisp connection:** boxes marked *Lisp connection* show the Scheme
  procedures of SICP section 2.1, from which this lecture is taken. They are
  not examined.

**Examinations.** Exam 4 takes place this week. It covers Week 5:
higher-order functions. Data abstraction is not part of it. The material of
this lecture and of next week is examined in Exam 5, in Week 8.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Explain why a program needs compound data, and build and take apart pairs
   with `pair`, `first`, and `rest`.
2. Design a data type as a constructor, selectors, and the promises that
   they keep.
3. Write the operations of a data type before its representation exists, and
   in terms of the constructor and the selectors only.
4. Name the abstraction barriers of a program, find code that breaks one,
   and say what the violation costs.
5. Change the representation of a data type without changing the programs
   that use it.
6. Read and draw nested pairs as boxes and pointers.
7. Explain how a pair can be made of functions alone, and what that says
   about what data is.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | How can two numbers be one value? | Build exact rational arithmetic on top of pairs |
| 2 | What separates the use of data from its representation? | Find barrier violations; change a representation and watch what breaks |
| 3 | What is data? | Make pairs from functions alone; compute with intervals |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Compound data

### 1. One value with two parts

Parts I and II of this course were about functions. The data stayed simple:
every value was a number, a boolean, a string, or a function. That is not
enough for a problem as old as arithmetic itself, the fraction.

```python
>>> 1 / 2 + 1 / 3
0.8333333333333333
>>> 5 / 6
0.8333333333333334
>>> 1 / 2 + 1 / 3 == 5 / 6
False
```

On paper, 1/2 + 1/3 is 5/6, exactly. A float cannot hold 1/3 exactly.
Python computes with approximations, and the two results differ in the last
digit. To compute with fractions as we do on paper, a program must keep two
integers for every fraction: its **numerator** and its **denominator**. A
number that can be written this way, as `n`/`d` with integers `n` and `d`,
is a **rational number**.

Let us try it with the tools that we have. A function returns one value, so
the sum of two fractions needs two functions:

```python
def add_numer(n1, d1, n2, d2):
    """Return the numerator of n1/d1 + n2/d2."""
    return n1 * d2 + n2 * d1

def add_denom(n1, d1, n2, d2):
    """Return the denominator of n1/d1 + n2/d2."""
    return d1 * d2
```

```python
>>> add_numer(1, 2, 1, 3)
5
>>> add_denom(1, 2, 1, 3)
6
```

It works, and it is miserable. Here is 1/2 + 1/3 + 1/6:

```python
>>> add_numer(add_numer(1, 2, 1, 3), add_denom(1, 2, 1, 3), 1, 6)
36
>>> add_denom(add_numer(1, 2, 1, 3), add_denom(1, 2, 1, 3), 1, 6)
36
```

Three things are wrong with this program.

- Every fraction takes two names or two arguments, and the reader must
  remember which numerator belongs to which denominator.
- Every operation is two functions, and each sum is computed twice.
- The idea of the program, *a rational number*, appears nowhere in it. There
  are only loose integers.

Week 5 began in the same way: an idea that was used again and again had no
name. There the idea was a computation, and the answer was to make it a
value, a function. Here the idea is a *thing with parts*. The answer is the
same: make it one value.

A value that is made of other values is **compound data**. With it we can
write what we mean:

```text
add_rat(x, y)        x, y, and the result are rational numbers: one value each
```

This week has two subjects. The first is the glue: how two values become
one. The second is larger, and it will stay with us for the rest of the
course. It is **data abstraction**: writing programs so that the *use* of a
kind of data does not depend on how the data is *represented*.

### 2. Wishful thinking

We do not know yet how to glue two integers together. We do not need to
know. Suppose that somebody has already written three functions for us:

| Function | What it returns |
|----------|-----------------|
| `make_rat(n, d)` | the rational number `n`/`d` |
| `numer(x)` | the numerator of the rational number `x` |
| `denom(x)` | the denominator of the rational number `x` |

`make_rat` builds a value from its parts. Such a function is a
**constructor**. `numer` and `denom` give a part back. Such functions are
**selectors**.

With these three functions the arithmetic of fractions can be written down
from the rules of school:

```text
n1     n2     n1 * d2 + n2 * d1          n1     n2     n1 * n2
---- + ---- = -----------------          ---- * ---- = -------
d1     d2          d1 * d2               d1     d2     d1 * d2

n1     n2     n1 * d2 - n2 * d1          n1     n2     n1 * d2
---- - ---- = -----------------          ---- / ---- = -------
d1     d2          d1 * d2               d1     d2     d1 * n2

n1     n2
---- = ----   if and only if   n1 * d2 = n2 * d1
d1     d2
```

```python
def add_rat(x, y):
    """Return the sum of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y) + numer(y) * denom(x),
                    denom(x) * denom(y))

def sub_rat(x, y):
    """Return the difference x - y of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y) - numer(y) * denom(x),
                    denom(x) * denom(y))

def mul_rat(x, y):
    """Return the product of the rational numbers x and y."""
    return make_rat(numer(x) * numer(y), denom(x) * denom(y))

def div_rat(x, y):
    """Return the quotient x / y of the rational numbers x and y."""
    return make_rat(numer(x) * denom(y), denom(x) * numer(y))

def equal_rat(x, y):
    """Return True if the rational numbers x and y are equal."""
    return numer(x) * denom(y) == numer(y) * denom(x)

def print_rat(x):
    """Print the rational number x in the form numerator/denominator."""
    print(numer(x), "/", denom(x), sep="")
```

In `print_rat`, the keyword argument `sep=""` tells `print` to put nothing
between the values. Without it, `print` would separate them by spaces.

Python accepts these six definitions although `make_rat`, `numer`, and
`denom` do not exist. A name in a function body is looked up when the
function is *called*, not when it is defined. So the definitions are a
program that is waiting for three functions.

This way of working has a name: **wishful thinking**. Write the program that
you wish you could write, in terms of functions that you wish you had. Then
write those functions. The six functions above are finished. Whatever
`make_rat`, `numer`, and `denom` turn out to be, we will not touch the six
again.

### 3. Pairs

Now we need the glue. This course has a small library, the module `sicp`,
and its first three functions are all that we need.

```python
from sicp import pair, first, rest
```

```python
>>> p = pair(1, 2)
>>> p
pair(1, 2)
>>> first(p)
1
>>> rest(p)
2
```

`pair(a, b)` makes one value out of two: a **pair**. `first` and `rest` give
the two parts back. That is the whole story of pairs:

> **What a pair promises**
>
> For all values `a` and `b`: `first(pair(a, b))` is `a`, and
> `rest(pair(a, b))` is `b`.

A pair is a value like any other. A name can be bound to it, it can be an
argument, a function can return it, and it can be a *part of another pair*:

```python
>>> q = pair(p, 3)
>>> q
pair(pair(1, 2), 3)
>>> first(q)
pair(1, 2)
>>> first(first(q))
1
>>> rest(q)
3
```

Pairs are usually drawn as boxes with two halves. A half holds a simple
value, or it holds a pointer, an arrow to another pair.

```text
  p                      q
  │                      │
  ▼                      ▼
┌───┬───┐              ┌───┬───┐
│ 1 │ 2 │              │ ● │ 3 │
└───┴───┘              └─┼─┴───┘
                         │
                         ▼   this is the pair p; it is not a copy
                       ┌───┬───┐
                       │ 1 │ 2 │
                       └───┴───┘
```

This drawing is a **box-and-pointer diagram**. In the figure below, step
through the program and watch the boxes appear. A name stands next to the
pair that it is bound to.

<!-- figure: trace
view: frames
program:
    from sicp import pair, first, rest

    p = pair(1, 2)
    q = pair(p, 3)
    r = pair(q, pair(4, 5))
    n = first(first(q))
-->

`first` and `rest` take a pair and nothing else. For any other argument they
stop with a message:

```python
>>> first(5)
Traceback (most recent call last):
  ...
TypeError: first needs a pair, but its argument is 5
```

The module has a fourth function for pairs. `is_pair` tells whether a value
is a pair:

```python
>>> from sicp import is_pair
>>> is_pair(q)
True
>>> is_pair(rest(q))
False
```

The file `sicp.py` is in the folders of this week's examples and practice
problems. Keep it in the folder of your own programs as well: Python looks
for a module in the folder of the program that imports it. On the pages of
the course website the module is built in.

Why is the second selector called `rest` and not `second`? Next week we
build long sequences out of pairs. There the first part of a pair is the
first element of a sequence, and the other part is the rest of the sequence.

> **Supporting.** Python has compound data of its own: tuples, lists, and
> dictionaries, which this course reaches in Weeks 7 and 10, and classes,
> in Week 11. We start with pairs because a pair is the smallest possible
> glue, and everything larger can be built from it. This week and the next
> show how.

> **Lisp connection.** The pair is the one data structure from which Lisp
> builds all others. Its three procedures have famous names:
>
> ```scheme
> (define p (cons 1 2))
>
> (car p)     ; 1
> (cdr p)     ; 2
> ```
>
> `cons` stands for *construct*. `car` and `cdr` (say "could-er") are relics
> of the IBM 704, the computer on which Lisp was first implemented at the
> end of the 1950s: "contents of the address part of the register" and
> "contents of the decrement part of the register", the two fields of a
> machine word in which the parts of a pair were stored. The machine is long
> gone, and the names have stayed for more than sixty years. Scheme prints
> the pair above as `(1 . 2)`. Our `pair`, `first`, and `rest` are `cons`,
> `car`, and `cdr` with plain names.

#### Try it now [Core live] — take pairs apart (4 minutes)

Two pairs are given. Write down the value of each expression, then check in
the interpreter.

```python
a = pair(3, 4)
b = pair(a, pair(5, 6))
```

```python
first(a) + rest(a)
first(rest(b))
rest(first(b))
first(pair(pair(7, 8), 9))
rest(pair(1, pair(2, 3)))
```

<details>
<summary>Reveal solution</summary>

```python
>>> first(a) + rest(a)
7
>>> first(rest(b))
5
>>> rest(first(b))
4
>>> first(pair(pair(7, 8), 9))
pair(7, 8)
>>> rest(pair(1, pair(2, 3)))
pair(2, 3)
```

Read a nested selection from the inside out. In `first(rest(b))`, the rest
of `b` is the pair `pair(5, 6)`, and its first part is 5. The last two
values are pairs themselves: a part of a pair may be any value.

</details>

### 4. Rational numbers from pairs

With pairs, the three functions that we wished for take one line each.

```python
def make_rat(n, d):
    """Return the rational number n/d."""
    return pair(n, d)

def numer(x):
    """Return the numerator of the rational number x."""
    return first(x)

def denom(x):
    """Return the denominator of the rational number x."""
    return rest(x)
```

The six functions of section 2 were waiting for these. Now they run:

```python
>>> half = make_rat(1, 2)
>>> third = make_rat(1, 3)
>>> print_rat(add_rat(half, third))
5/6
>>> print_rat(sub_rat(half, third))
1/6
>>> print_rat(mul_rat(half, third))
1/6
>>> print_rat(div_rat(half, third))
3/2
>>> equal_rat(make_rat(2, 4), half)
True
```

Compare this with section 1. A fraction is one value with one name. An
operation is one function. And because `add_rat` returns the kind of value
that it takes, its result can be an argument again. Here is
1/2 + 1/3 + 1/6:

```python
>>> print_rat(add_rat(add_rat(half, third), make_rat(1, 6)))
36/36
```

The figure shows how an expression with rational numbers is evaluated. Watch
the three kinds of function take turns: `mul_rat` is replaced by a call to
`make_rat`, `numer`, and `denom`, and these are replaced by calls to `pair`,
`first`, and `rest`.

<!-- figure: eval
setup: from sicp import pair, first, rest
function: make_rat
function: numer
function: denom
function: mul_rat
expand: yes
expr: numer(mul_rat(make_rat(1, 2), make_rat(3, 4)))
expr: denom(mul_rat(make_rat(1, 2), make_rat(3, 4)))
-->

> **Lisp connection.** This is how SICP writes the same program in
> section 2.1.1:
>
> ```scheme
> (define (make-rat n d) (cons n d))
> (define (numer x) (car x))
> (define (denom x) (cdr x))
>
> (define (add-rat x y)
>   (make-rat (+ (* (numer x) (denom y))
>                (* (numer y) (denom x)))
>             (* (denom x) (denom y))))
> ```
>
> The names and the structure are the same, which is no accident: our
> program is a translation. SICP introduces `add-rat` before `make-rat`, as
> we did, and calls the strategy *wishful thinking*.

### 5. A change in one place

The answers of section 4 are correct, and some of them are ugly.

```python
>>> print_rat(add_rat(third, third))
6/9
>>> print_rat(make_rat(1, -2))
1/-2
>>> print_rat(make_rat(1, 0))
1/0
```

1/3 + 1/3 should be 2/3: a fraction is normally written in **lowest terms**,
with a numerator and a denominator that have no common factor. A negative
fraction is normally written with the sign on top, as -1/2. And 1/0 is not
a number at all, so the program should not accept it.

Where must the program change? We could reduce the result in `add_rat`, and
again in `sub_rat`, in `mul_rat`, and in `div_rat`. But there is one place
through which *every* rational number passes when it is made: the
constructor. So we repair `make_rat`, and nothing else.

To reduce a fraction, divide both parts by their greatest common divisor.
Week 3 computed it with Euclid's algorithm.

```python
def gcd(a, b):
    """Return the greatest common divisor of the non-negative integers a and b."""
    while b != 0:
        a, b = b, a % b
    return a

def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0.

    The numerator and the denominator of the result have no common factor,
    and the denominator is positive.
    """
    assert d != 0, "the denominator of a rational number cannot be 0"
    g = gcd(abs(n), abs(d))
    if d < 0:
        g = -g
    return pair(n // g, d // g)
```

`gcd` expects non-negative integers, so it gets the absolute values. If `d`
is negative, both parts are divided by `-g`: this reduces the fraction and
moves the sign to the numerator in one step.

```python
>>> print_rat(add_rat(third, third))
2/3
>>> print_rat(make_rat(1, -2))
-1/2
>>> print_rat(make_rat(-6, -9))
2/3
>>> print_rat(add_rat(add_rat(half, third), make_rat(1, 6)))
1/1
>>> print_rat(sub_rat(third, half))
-1/6
>>> print_rat(div_rat(half, make_rat(-1, 3)))
-3/2
```

```python
>>> make_rat(1, 0)
Traceback (most recent call last):
  ...
AssertionError: the denominator of a rational number cannot be 0
```

One function changed. `add_rat`, `sub_rat`, `mul_rat`, `div_rat`,
`equal_rat`, and `print_rat` are the text of section 2, untouched, and all
of them give better answers. This is the first benefit of a constructor: a
rule that must hold for every value of a type is written once.

The docstring of the new `make_rat` makes three promises about every
rational number: lowest terms, a positive denominator, and no denominator 0.
A statement that is true of every value of a type is an **invariant** of the
type. (Week 3 used the word for a statement that stays true in every pass of
a loop.) Code that works with rational numbers may rely on the invariant.
The next exercise does.

> **Supporting.** Python's standard library has exact rational numbers too:
>
> ```python
> >>> from fractions import Fraction
> >>> Fraction(1, 2) + Fraction(1, 3)
> Fraction(5, 6)
> >>> Fraction(6, 9)
> Fraction(2, 3)
> ```
>
> In real work you would use `Fraction`. We build our own type to see how
> such a type is made. `Fraction` is built on the same plan: a constructor
> that reduces to lowest terms, and operations on top of it.

#### Try it now [Core live] — three more operations (8 minutes)

Write three functions. Use `make_rat`, `numer`, and `denom`; do not use
`pair`, `first`, or `rest`.

- `neg_rat(x)` returns the rational number −`x`.
- `less_rat(x, y)` returns `True` if `x` is smaller than `y`. You may rely
  on the invariant: denominators are positive.
- `rat_to_float(x)` returns the float that is nearest to `x`.

<details>
<summary>Reveal solution</summary>

```python
def neg_rat(x):
    """Return the rational number -x.

    >>> print_rat(neg_rat(make_rat(1, 2)))
    -1/2
    >>> print_rat(neg_rat(make_rat(-2, 3)))
    2/3
    """
    return make_rat(-numer(x), denom(x))

def less_rat(x, y):
    """Return True if the rational number x is smaller than y.

    >>> less_rat(make_rat(1, 3), make_rat(1, 2))
    True
    >>> less_rat(make_rat(1, 2), make_rat(1, 3))
    False
    >>> less_rat(make_rat(1, -2), make_rat(1, 3))
    True
    >>> less_rat(make_rat(2, 4), make_rat(1, 2))
    False
    """
    return numer(x) * denom(y) < numer(y) * denom(x)

def rat_to_float(x):
    """Return the float nearest to the rational number x.

    >>> rat_to_float(make_rat(3, 4))
    0.75
    >>> rat_to_float(make_rat(-1, 8))
    -0.125
    """
    return numer(x) / denom(x)
```

`less_rat` multiplies both sides of `n1/d1 < n2/d2` by `d1 * d2`. That
keeps the direction of `<` only if the product is positive, which the
invariant guarantees. With the `make_rat` of section 4, which could store
1/-2, the third example would give the wrong answer. A promise that the
constructor keeps makes every other function simpler.

</details>

---

## Hour 2 — Abstraction barriers

### 6. Layers

Look at the program of Hour 1 as a whole. Its functions form layers, and
every layer talks about rational numbers in different words.

```text
  Layer                                        To this layer, a rational number is

  programs that use rational numbers           a number
 ─────────────────────────────────────────
  add_rat   sub_rat   mul_rat   div_rat        a number that has a numerator
  equal_rat   print_rat                        and a denominator
 ─────────────────────────────────────────
  make_rat   numer   denom                     a pair of two integers
 ─────────────────────────────────────────
  pair   first   rest                          (nothing: it knows only pairs)
 ─────────────────────────────────────────
  the module sicp
```

Each horizontal line is an **abstraction barrier**. The functions above a
line use the functions directly below it, and nothing further down.
`add_rat` calls `make_rat`, `numer`, and `denom`. It never calls `pair`,
`first`, or `rest`: it does not know that a rational number is a pair. A
program that adds fractions calls `add_rat`. It does not know the formula
for adding fractions.

The figure shows the calls that one line of such a program causes. Read the
tree from the top: every function calls only its own layer and the layer
below. The tree ends at `make_rat`, `numer`, and `denom`, because the
functions of the module `sicp` are not traced: the figure respects that
barrier too.

<!-- figure: trace
view: tree
setup: from sicp import pair, first, rest
function: gcd
function: make_rat
function: numer
function: denom
function: add_rat
function: print_rat
program:
    half = make_rat(1, 2)
    third = make_rat(1, 3)
    print_rat(add_rat(half, third))
-->

Why build programs this way? There are three reasons, and the first one we
have seen.

- **A change stays in one layer.** Section 5 changed how rational numbers
  are made. One function changed.
- **One layer can be understood at a time.** To check `add_rat`, you need
  the formula for adding fractions and the promises of three functions. You
  do not need to know how pairs work.
- **The work can be divided.** Two people can write two layers at the same
  time, if they agree on the functions between them. One of the two may be
  an AI system. Week 1 named *taking a large problem apart* as a job that
  remains yours: choosing the parts, giving each one a clear task, and
  checking each one. An abstraction barrier is the place where a problem
  comes apart, and the promises at the barrier are what you check.

### 7. What a violation costs

Nothing in Python enforces a barrier. Here are two functions that tell
whether a rational number is an integer, such as 4/2 or 6/1.

```python
def is_whole(x):
    """Return True if the rational number x is an integer."""
    return denom(x) == 1

def is_whole_bad(x):
    """Return True if the rational number x is an integer."""
    return rest(x) == 1
```

The second one reaches through the barrier. Its author knows that a rational
number is a pair with the denominator in the rest, and uses that knowledge
directly. Both functions work:

```python
>>> two = make_rat(4, 2)
>>> is_whole(two)
True
>>> is_whole_bad(two)
True
>>> is_whole_bad(half)
False
```

So where is the harm? It appears on the day the representation changes.
Suppose that a program makes millions of rational numbers and looks at only
a few of them. Computing a greatest common divisor for every one is then
wasted work. It is better to store the two integers as they come and to
reduce only when somebody asks for a part. SICP proposes exactly this change
in section 2.1.2.

```python
def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0."""
    assert d != 0, "the denominator of a rational number cannot be 0"
    return pair(n, d)

def divisor_of(x):
    """Return the number by which both parts of the stored pair x are divided."""
    g = gcd(abs(first(x)), abs(rest(x)))
    return -g if rest(x) < 0 else g

def numer(x):
    """Return the numerator of the rational number x, in lowest terms."""
    return first(x) // divisor_of(x)

def denom(x):
    """Return the denominator of the rational number x; it is positive."""
    return rest(x) // divisor_of(x)
```

The promises of the three functions are the same as before. Only the moment
of the work has moved, from the constructor to the selectors. Now run the
programs again.

```python
>>> two = make_rat(4, 2)
>>> two
pair(4, 2)
>>> print_rat(two)
2/1
>>> print_rat(add_rat(make_rat(1, 3), make_rat(1, 3)))
2/3
>>> print_rat(div_rat(make_rat(1, 2), make_rat(-1, 3)))
-3/2
>>> is_whole(two)
True
>>> is_whole_bad(two)
False
```

Every function that stayed above the barrier gives the same answers as
before. `is_whole_bad` is now wrong, because the rest of the stored pair is
2. Notice *how* it is wrong: there is no error message. The function
returns `False`, as if nothing had happened, and somewhere far away a
program draws a wrong conclusion.

That is the cost of a violation. It costs nothing on the day it is written.
It costs on the day the representation changes, and by then nobody remembers
which functions looked inside.

Both representations are correct, and which one is better depends on the
program. We go back to the first one, which reduces in the constructor:

```python
def make_rat(n, d):
    """Return the rational number n/d, for integers n and d with d not 0.

    The numerator and the denominator of the result have no common factor,
    and the denominator is positive.
    """
    assert d != 0, "the denominator of a rational number cannot be 0"
    g = gcd(abs(n), abs(d))
    if d < 0:
        g = -g
    return pair(n // g, d // g)

def numer(x):
    """Return the numerator of the rational number x."""
    return first(x)

def denom(x):
    """Return the denominator of the rational number x."""
    return rest(x)
```

#### Try it now [Core live] — find the violations (6 minutes)

Four functions for rational numbers are given. All four give correct answers
for `make_rat(2, 3)`.

```python
def half_of(x):
    return make_rat(numer(x), denom(x) * 2)

def is_positive(x):
    return first(x) > 0

def reciprocal(x):
    return pair(rest(x), first(x))

def cube_rat(x):
    return mul_rat(x, mul_rat(x, x))
```

First decide which of them break the abstraction barrier. Then predict what
these two lines display. The representation is the one that reduces in the
constructor.

```python
print_rat(reciprocal(make_rat(-1, 2)))
print_rat(reciprocal(make_rat(0, 5)))
```

<details>
<summary>Reveal solution</summary>

`is_positive` and `reciprocal` break the barrier: they use `first`, `rest`,
and `pair`. `half_of` and `cube_rat` stay above it.

```python
>>> print_rat(reciprocal(make_rat(-1, 2)))
2/-1
>>> print_rat(reciprocal(make_rat(0, 5)))
1/0
```

`reciprocal` builds its result with `pair`, so the result never passes
through `make_rat`. It gets no sign on top, and nothing stops a denominator
0. The function has broken the invariant of the type, and every function
that relies on the invariant, such as `less_rat`, can now be wrong.

The repairs use the layer below and nothing deeper: `is_positive` should
return `numer(x) > 0`, and `reciprocal` should return
`make_rat(denom(x), numer(x))`. Then -1/2 becomes -2/1, and the reciprocal of
0 stops with the message of `make_rat`.

The violation in `is_positive` is harmless under this representation and
wrong under the one that reduces in the selectors, where `make_rat(1, -3)`
is stored as `pair(1, -3)`. A violation may sleep for years.

</details>

### 8. Data made of data

The parts of a pair may be pairs. So a data type can be built from another
data type, in the way a function is built from other functions. Take
geometry. A point in the plane has two coordinates:

```python
def make_point(x, y):
    """Return the point with the coordinates x and y."""
    return pair(x, y)

def x_point(p):
    """Return the x coordinate of the point p."""
    return first(p)

def y_point(p):
    """Return the y coordinate of the point p."""
    return rest(p)

def print_point(p):
    """Print the point p in the form (x, y)."""
    print("(", x_point(p), ", ", y_point(p), ")", sep="")
```

A line segment has two end points:

```python
def make_segment(start, end):
    """Return the line segment from the point start to the point end."""
    return pair(start, end)

def start_segment(s):
    """Return the point at which the segment s starts."""
    return first(s)

def end_segment(s):
    """Return the point at which the segment s ends."""
    return rest(s)

def midpoint(s):
    """Return the point in the middle of the segment s."""
    a, b = start_segment(s), end_segment(s)
    return make_point((x_point(a) + x_point(b)) / 2,
                      (y_point(a) + y_point(b)) / 2)
```

```python
>>> a = make_point(1, 2)
>>> b = make_point(5, 8)
>>> s = make_segment(a, b)
>>> print_point(midpoint(s))
(3.0, 5.0)
>>> s
pair(pair(1, 2), pair(5, 8))
```

A segment is stored as a pair of pairs:

```text
  s
  │
  ▼
┌───┬───┐      ┌───┬───┐
│ ● │ ●─┼─────►│ 5 │ 8 │  b
└─┼─┴───┘      └───┴───┘
  │
  ▼
┌───┬───┐
│ 1 │ 2 │  a
└───┴───┘
```

But `midpoint` does not say so. It is written in the words of its own
layer, *start*, *end*, and *x coordinate*. There are two barriers in this
program: one between segments and points, and one between points and pairs.

<!-- figure: trace
view: frames
setup: from sicp import pair, first, rest
function: make_point
function: x_point
function: y_point
function: make_segment
function: start_segment
function: end_segment
function: midpoint
program:
    a = make_point(1, 2)
    b = make_point(5, 8)
    s = make_segment(a, b)
    m = midpoint(s)
-->

One warning before we go on.

```python
>>> print_rat(a)
1/2
```

`a` is a point, and `print_rat` printed it as a fraction without complaint.
To Python, a point and a rational number are the same kind of value, a pair
of two numbers. The types *point* and *rational number* exist in our heads
and in the names of our functions. Keeping them apart is the programmer's
job for now. Week 11 shows how a program can tell Python about its types.

#### Try it now [Core live] — distances (8 minutes)

Write three functions. Import `sqrt` from `math`. Stay above the barriers:
use the functions for points and segments, not `pair`, `first`, or `rest`.

- `distance(p, q)` returns the distance between the points `p` and `q`.
- `segment_length(s)` returns the length of the segment `s`.
- `translate(p, dx, dy)` returns the point that lies `dx` to the right of
  `p` and `dy` above it.

<details>
<summary>Reveal solution</summary>

```python
from math import sqrt

def distance(p, q):
    """Return the distance between the points p and q.

    >>> distance(make_point(0, 0), make_point(3, 4))
    5.0
    >>> distance(make_point(1, 2), make_point(1, 2))
    0.0
    """
    dx = x_point(p) - x_point(q)
    dy = y_point(p) - y_point(q)
    return sqrt(dx * dx + dy * dy)

def segment_length(s):
    """Return the length of the segment s.

    >>> segment_length(make_segment(make_point(1, 2), make_point(4, 6)))
    5.0
    """
    return distance(start_segment(s), end_segment(s))

def translate(p, dx, dy):
    """Return the point that lies dx to the right of p and dy above it.

    >>> print_point(translate(make_point(1, 2), 10, 20))
    (11, 22)
    """
    return make_point(x_point(p) + dx, y_point(p) + dy)
```

`segment_length` is one line, because `distance` already exists. A function
should use the highest layer that does the job. Had we written it with four
calls to `first` and `rest`, it would be longer, it would be harder to read,
and it would break twice if the representation of points or of segments
changed.

</details>

### 9. One type, two representations

How much freedom does a barrier give? More than the last sections showed.
Here is a type for the time of day, such as 09:50.

```python
def make_time(h, m):
    """Return the time of day h:m, for 0 <= h < 24 and 0 <= m < 60."""
    return pair(h, m)

def hours(t):
    """Return the hours of the time of day t."""
    return first(t)

def minutes(t):
    """Return the minutes of the time of day t."""
    return rest(t)
```

Three operations stand above the barrier:

```python
def print_time(t):
    """Print the time of day t with two digits for each part, as in 09:05."""
    h, m = hours(t), minutes(t)
    print(h // 10, h % 10, ":", m // 10, m % 10, sep="")

def add_minutes(t, k):
    """Return the time of day that comes k minutes after t, for k >= 0."""
    total = hours(t) * 60 + minutes(t) + k
    return make_time(total // 60 % 24, total % 60)

def is_earlier(t, u):
    """Return True if the time of day t is earlier than u."""
    return hours(t) * 60 + minutes(t) < hours(u) * 60 + minutes(u)
```

```python
>>> start = make_time(9, 50)
>>> end = add_minutes(start, 135)
>>> print_time(end)
12:05
>>> print_time(add_minutes(make_time(23, 30), 45))
00:15
>>> is_earlier(start, end)
True
>>> start
pair(9, 50)
```

Now a second representation. A time of day is stored as one integer: the
number of minutes since midnight.

```python
def make_time(h, m):
    """Return the time of day h:m, for 0 <= h < 24 and 0 <= m < 60."""
    return h * 60 + m

def hours(t):
    """Return the hours of the time of day t."""
    return t // 60

def minutes(t):
    """Return the minutes of the time of day t."""
    return t % 60
```

The three operations are not touched. The same session gives the same
answers, except in its last line:

```python
>>> start = make_time(9, 50)
>>> end = add_minutes(start, 135)
>>> print_time(end)
12:05
>>> print_time(add_minutes(make_time(23, 30), 45))
00:15
>>> is_earlier(start, end)
True
>>> start
590
```

There is no pair any more. A time of day is the integer 590, and
`print_time`, `add_minutes`, and `is_earlier` did not notice. So the right
answer to the question "what is a time of day in this program?" is not "a
pair", and it is not "an integer". It is: *whatever `make_time` returns*,
as long as `hours` and `minutes` give back what was put in.

With the new representation, `is_earlier(t, u)` could be written as `t < u`.
Resist. That line would know what only the three functions below the barrier
may know, and it would break on the day somebody stores seconds.

The pattern of this hour can be used for any new kind of data:

1. Say what a value of the type means, in words: *a time of day has hours
   from 0 to 23 and minutes from 0 to 59*.
2. Choose the constructor and the selectors, and write down their promises,
   including the invariant.
3. Write the operations of the type with the constructor and the selectors
   only. They can be written before step 4: wishful thinking.
4. Choose a representation, and write the constructor and the selectors.
5. Test through the constructor and the selectors, so that the tests
   survive a change of representation.

---

## Hour 3 — What is data?

### 10. A type is what its functions promise

Hour 2 ended with an odd fact: a time of day was a pair, then it was an
integer, and no program noticed. A rational number was stored reduced, then
unreduced, and no program that stayed above the barrier noticed.

So the functions of a type and the promises that they keep are *all* that
the rest of a program knows about the type. We can turn this around and take
it as the definition:

> **What data is**
>
> A kind of data is given by a constructor, selectors, and the promises that
> connect them. Anything that keeps the promises is a correct
> representation.

For rational numbers the central promise is: if `x` is `make_rat(n, d)`,
then `numer(x)` divided by `denom(x)` equals `n` divided by `d`. Both
representations of section 7 keep it.

What about pairs? For two hours we have used `pair`, `first`, and `rest`
without asking how the module `sicp` makes a pair. We know only the promise
of section 3: `first(pair(a, b))` is `a`, and `rest(pair(a, b))` is `b`. By
the definition above, anything that keeps this promise is a pair. The next
section takes that literally.

### 11. Pairs made of functions

Here are three functions that use nothing but Week 5: a nested definition
and a function as a return value.

```python
def pair(a, b):
    """Return a pair with the first part a and the rest b."""
    def get(part):
        if part == 0:
            return a
        return b
    return get

def first(p):
    """Return the first part of the pair p."""
    return p(0)

def rest(p):
    """Return the rest of the pair p."""
    return p(1)
```

```python
>>> p = pair(1, 2)
>>> first(p)
1
>>> rest(p)
2
>>> q = pair(p, 3)
>>> first(first(q))
1
```

The promise holds. `pair(1, 2)` returns the function `get`. Its parent is
the frame of that call to `pair`, in which `a` is 1 and `b` is 2. `first(p)`
calls `get(0)`, and `get` finds `a` in its parent frame. In Week 5 such a
function was called a closure. Here the closure *is* the pair:

```text
Global frame
    pair   ──► function pair(a, b)   [parent=Global]
    first  ──► function first(p)     [parent=Global]
    rest   ──► function rest(p)      [parent=Global]
    p      ──► function get(part)    [parent=f1]

f1: pair(1, 2)   [parent=Global]     this frame holds the two parts
    a      1
    b      2
    get    ──► function get(part)    [parent=f1]
```

<!-- figure: trace
view: frames
program:
    def pair(a, b):
        def get(part):
            if part == 0:
                return a
            return b
        return get

    def first(p):
        return p(0)

    def rest(p):
        return p(1)

    p = pair(1, 2)
    n = first(p) + rest(p)
-->

We have just replaced the bottom layer of every program in this lecture.
The layers above do not notice:

```python
>>> third = make_rat(1, 3)
>>> print_rat(add_rat(third, third))
2/3
>>> print_point(midpoint(make_segment(make_point(1, 2), make_point(5, 8))))
(3.0, 5.0)
```

These rational numbers, points, and segments are made of functions and of
nothing else. There is no glue in this program that is not a function.

This is not how pairs are made in practice. Look at one:

```python
>>> p
<function pair.<locals>.get at 0x...>
```

A pair that prints as `pair(1, 2)` is easier to work with, and so is a
`first` that explains what is wrong with its argument. That is why the
module `sicp` represents pairs differently, with a feature of Week 11. But
by the definition of section 10, both are pairs. The point of this section
is the idea: **data can be represented by functions**. The line between
*data* and *function*, which looked so clear in Week 1, is thin.

The function `get` takes a request, 0 or 1, and answers it. A value that is
a function waiting for requests is the seed of an idea called **message
passing**. It grows into objects in Week 11.

For the rest of the course we use the pairs of the module again:

```python
from sicp import pair, first, rest
```

> **Lisp connection.** SICP section 2.1.3 makes the same point with the
> same program:
>
> ```scheme
> (define (cons x y)
>   (define (dispatch m)
>     (cond ((= m 0) x)
>           ((= m 1) y)
>           (else (error "Argument not 0 or 1 -- CONS" m))))
>   dispatch)
>
> (define (car z) (z 0))
> (define (cdr z) (z 1))
> ```
>
> SICP adds that this representation, "although obscure, is a perfectly
> adequate way to represent pairs", because it fulfils the only conditions
> that pairs need to fulfil. Exercise 2.4 of the book gives a second
> representation by procedures. It is the next exercise.

#### Try it now [Core live] — a second pair of functions (7 minutes)

Here is another representation of pairs, with `lambda` expressions. The pair
is a function that takes a function `m` and applies it to both parts.

```python
def pair2(a, b):
    """Return a pair with the first part a and the rest b."""
    return lambda m: m(a, b)

def first2(p):
    """Return the first part of the pair p."""
    return p(lambda a, b: a)
```

Write `rest2(p)`. Then convince yourself that `first2(pair2(1, 2))` is 1:
evaluate the expression by hand with the substitution model of Week 5.

<details>
<summary>Reveal solution</summary>

```python
def rest2(p):
    """Return the rest of the pair p.

    >>> rest2(pair2(1, 2))
    2
    >>> first2(rest2(pair2(1, pair2(2, 3))))
    2
    >>> rest2(rest2(pair2(1, pair2(2, 3))))
    3
    """
    return p(lambda a, b: b)
```

A pair hands both parts to the function that it receives, and that function
chooses one. `first2` sends a function that returns its first argument, so
`rest2` sends one that returns its second argument. The figure does the
substitution step by step.

<!-- figure: eval
function: pair2
function: first2
expand: yes
expr: first2(pair2(1, 2))
-->

</details>

### 12. A larger example: interval arithmetic

The last example of the week is a small system of its own, from SICP
section 2.1.4. An engineer measures with limited precision. A resistor that
is labelled "100 ohms, 5%" has a resistance somewhere between 95 and 105
ohms. To compute with such quantities, we compute with **intervals**: an
interval has a lower bound and an upper bound, and the true value lies
between them.

Constructor and selectors first, then the arithmetic above them.

```python
def make_interval(low, high):
    """Return the interval from low to high, for low <= high."""
    return pair(low, high)

def lower_bound(i):
    """Return the lower bound of the interval i."""
    return first(i)

def upper_bound(i):
    """Return the upper bound of the interval i."""
    return rest(i)

def print_interval(i):
    """Print the interval i in the form [low, high]."""
    print("[", lower_bound(i), ", ", upper_bound(i), "]", sep="")
```

The sum of two intervals must contain every possible sum of a value from the
first and a value from the second. The smallest possible sum is the sum of
the lower bounds, and the largest is the sum of the upper bounds.

```python
def add_interval(x, y):
    """Return the interval of all sums a + b, for a in x and b in y."""
    return make_interval(lower_bound(x) + lower_bound(y),
                         upper_bound(x) + upper_bound(y))
```

A product is less simple, because bounds may be negative: the smallest
product may come from any of the four combinations of bounds. So we compute
all four and take the smallest and the largest.

```python
def mul_interval(x, y):
    """Return the interval of all products a * b, for a in x and b in y."""
    p1 = lower_bound(x) * lower_bound(y)
    p2 = lower_bound(x) * upper_bound(y)
    p3 = upper_bound(x) * lower_bound(y)
    p4 = upper_bound(x) * upper_bound(y)
    return make_interval(min(p1, p2, p3, p4), max(p1, p2, p3, p4))
```

To divide, multiply by the reciprocal. The reciprocal of the interval from
`low` to `high` runs from `1 / high` to `1 / low`, as long as 0 does not lie
in the interval.

```python
def div_interval(x, y):
    """Return the interval of all quotients a / b, for a in x and b in y."""
    assert lower_bound(y) > 0 or upper_bound(y) < 0, "the divisor contains 0"
    return mul_interval(x, make_interval(1 / upper_bound(y), 1 / lower_bound(y)))
```

```python
>>> x = make_interval(1, 2)
>>> y = make_interval(3, 5)
>>> print_interval(add_interval(x, y))
[4, 7]
>>> print_interval(mul_interval(x, y))
[3, 10]
>>> print_interval(mul_interval(make_interval(-2, 3), make_interval(4, 5)))
[-10, 15]
>>> print_interval(div_interval(x, make_interval(4, 5)))
[0.2, 0.5]
```

```python
>>> div_interval(x, make_interval(-1, 1))
Traceback (most recent call last):
  ...
AssertionError: the divisor contains 0
```

This program has the shape of the rational numbers: three functions below a
barrier, and arithmetic above it that never mentions `pair`. Once the shape
is familiar, a new type takes a few minutes.

#### Try it now [Core live] — subtraction and width (7 minutes)

Write two functions above the barrier.

- `sub_interval(x, y)` returns the interval of all differences `a - b`, for
  `a` in `x` and `b` in `y`. Think first: which difference is the smallest
  one?
- `width(i)` returns half of the distance between the two bounds of `i`.
  The interval from 95 to 105 has the width 5.

<details>
<summary>Reveal solution</summary>

```python
def sub_interval(x, y):
    """Return the interval of all differences a - b, for a in x and b in y.

    >>> print_interval(sub_interval(make_interval(5, 8), make_interval(1, 2)))
    [3, 7]
    >>> print_interval(sub_interval(make_interval(1, 2), make_interval(1, 2)))
    [-1, 1]
    """
    return make_interval(lower_bound(x) - upper_bound(y),
                         upper_bound(x) - lower_bound(y))

def width(i):
    """Return half of the distance between the bounds of the interval i.

    >>> width(make_interval(95, 105))
    5.0
    >>> width(sub_interval(make_interval(5, 8), make_interval(1, 2)))
    2.0
    """
    return (upper_bound(i) - lower_bound(i)) / 2
```

The smallest difference is the smallest `a` minus the *largest* `b`. A
common mistake subtracts lower bound from lower bound, which gives the
"interval" from 4 to 6 for the first example and leaves out 3 = 5 − 2.

Look at the second example. An interval minus itself is not the interval
from 0 to 0. The arithmetic does not know that the two arguments are the
same quantity. It assumes two measurements that may differ. The box below
shows where that leads.

</details>

> **Supporting.** Two resistors in parallel have the resistance
> `r1 * r2 / (r1 + r2)`. For numbers, the formula `1 / (1 / r1 + 1 / r2)`
> gives the same value. For intervals it does not:
>
> ```python
> def par1(r1, r2):
>     """Return r1 * r2 / (r1 + r2), for the intervals r1 and r2."""
>     return div_interval(mul_interval(r1, r2), add_interval(r1, r2))
>
> def par2(r1, r2):
>     """Return 1 / (1 / r1 + 1 / r2), for the intervals r1 and r2."""
>     one = make_interval(1, 1)
>     return div_interval(one, add_interval(div_interval(one, r1),
>                                           div_interval(one, r2)))
> ```
>
> ```python
> >>> r = make_interval(2, 4)
> >>> print_interval(par1(r, r))
> [0.5, 4.0]
> >>> print_interval(par2(r, r))
> [1.0, 2.0]
> >>> print_interval(div_interval(r, r))
> [0.5, 2.0]
> ```
>
> Two resistors between 2 and 4 ohms in parallel give between 1 and 2 ohms,
> so `par2` is right and `par1` is far too wide. In `par1` every resistor
> appears twice, and each appearance is treated as a new, independent
> measurement. The last line shows the cause in its smallest form: `r / r`
> is not the interval from 1 to 1. The laws of algebra that hold for
> numbers do not all hold for intervals. A new type of data has laws of its
> own, and they must be checked, not assumed. SICP leaves the question
> whether the problem can be avoided in general as Exercise 2.16, with the
> warning that it is very difficult.

### 13. Functions and data

Put the last two weeks side by side.

- In Week 5, functions became **values**. A function could be an argument
  and a result, like a number.
- This week, values turned out to be **made by functions**. A constructor
  and its selectors define a kind of data, and in section 11 a pair was a
  function and nothing more.

Both weeks say that an abstraction is defined by what can be *done* with it,
not by what it is made of. `summation` did not care which function computed
its terms. `add_rat` does not care how a rational number is stored. In both
cases there is a small agreement in the middle, a function with a promise,
and freedom on both sides of it.

That agreement is where you, the programmer, do the work that cannot be
handed over: you decide what the constructor and the selectors are, what
they promise, and how the promise is tested. Writing the code on either side
is the easier part.

---

## Summary

- **Compound data** is a value that is made of other values. It lets a
  program treat a thing with parts, such as a fraction, as one value.
- `pair(a, b)` glues two values together; `first` and `rest` give them
  back, and `is_pair` tells whether a value is a pair. The parts of a pair
  may be pairs. A **box-and-pointer diagram** shows a pair as a box with two
  halves.
- A **constructor** builds a value of a type, and **selectors** give its
  parts back: `make_rat`, `numer`, `denom`.
- **Wishful thinking:** write the operations of a type in terms of a
  constructor and selectors that do not exist yet, and write those
  afterwards.
- An **invariant** is a statement that is true of every value of a type.
  The constructor is the one place that establishes it: lowest terms, a
  positive denominator.
- An **abstraction barrier** separates the code that uses a type from the
  code that knows its representation. Functions above the barrier use the
  constructor and the selectors, and nothing below them.
- A violation of a barrier works until the representation changes. Then it
  fails, often without an error message.
- A type is defined by its constructor, its selectors, and the **promises**
  that connect them. Any representation that keeps the promises is correct:
  a time of day may be a pair or one integer.
- **Data can be represented by functions.** A pair can be a closure that
  holds the two parts in its parent frame.
- To design a type: say what a value means, choose the constructor and the
  selectors with their promises, write the operations above them, choose a
  representation, and test through the constructor and the selectors.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
from sicp import pair, first, rest

four = pair(pair(1, 2), pair(3, 4))
print(first(rest(four)), rest(first(four)), first(first(four)) + rest(rest(four)))
```

**2.**

```python
from sicp import pair, first, rest

inner = pair(1, 2)
outer = pair(inner, pair(inner, 3))
print(outer)
print(first(outer) == first(rest(outer)), rest(rest(outer)) == rest(inner) + 1)
```

**3.**

```python
from sicp import pair, first, rest

def make_rat(n, d):
    return pair(n, d)

def numer(x):
    return first(x)

def denom(x):
    return rest(x)

def add_rat(x, y):
    return make_rat(numer(x) * denom(y) + numer(y) * denom(x), denom(x) * denom(y))

quarter = make_rat(1, 4)
total = add_rat(quarter, quarter)
print(numer(total), denom(total))
```

**4.**

```python
from math import gcd
from sicp import pair, first, rest

def make_frac(n, d):
    return pair(n, d)

def top(x):
    return first(x) // gcd(first(x), rest(x))

def bottom(x):
    return rest(x) // gcd(first(x), rest(x))

frac = make_frac(6, 8)
print(top(frac), bottom(frac), first(frac), rest(frac))
```

**5.**

```python
def make_time(h, m):
    return h * 60 + m

def hours(t):
    return t // 60

def minutes(t):
    return t % 60

before = make_time(11, 50)
later = make_time(hours(before), minutes(before) + 25)
print(before, hours(later), minutes(later))
```

**6.**

```python
from sicp import pair, first, rest

def make_interval(low, high):
    return pair(low, high)

def lower(i):
    return first(i)

def upper(i):
    return rest(i)

def mul_interval(x, y):
    p1, p2 = lower(x) * lower(y), lower(x) * upper(y)
    p3, p4 = upper(x) * lower(y), upper(x) * upper(y)
    return make_interval(min(p1, p2, p3, p4), max(p1, p2, p3, p4))

product = mul_interval(make_interval(-1, 2), make_interval(3, 4))
print(lower(product), upper(product))
```

**7.**

```python
def pair(a, b):
    def get(part):
        if part == 0:
            return a
        return b
    return get

p = pair(10, 20)
q = pair(p, 30)
print(p(1), q(1), q(0)(0))
```

<details>
<summary>Reveal answers</summary>

The last line of each item displays the following. Item 2 has two lines.

```python
>>> print(first(rest(four)), rest(first(four)), first(first(four)) + rest(rest(four)))
3 2 5
>>> print(outer)
pair(pair(1, 2), pair(pair(1, 2), 3))
>>> print(first(outer) == first(rest(outer)), rest(rest(outer)) == rest(inner) + 1)
True True
>>> print(numer(total), denom(total))
8 16
>>> print(top(frac), bottom(frac), first(frac), rest(frac))
3 4 6 8
>>> print(before, hours(later), minutes(later))
710 12 15
>>> print(lower(product), upper(product))
-4 8
>>> print(p(1), q(1), q(0)(0))
20 30 10
```

- Item 1: read each selection from the inside out. The rest of `four` is
  `pair(3, 4)`, and its first part is 3. The last value is 1 + 4.
- Item 2: `print` shows a pair as the expression that would build it. The
  pair `inner` is a part of `outer` twice, so the two parts that are
  compared are the same pair. The second comparison is 3 == 2 + 1.
- Item 3: 1/4 + 1/4 is 8/16 with this constructor: (1 × 4 + 1 × 4) / (4 × 4).
  Nothing reduces the fraction, because this `make_rat` has no `gcd`.
- Item 4: the pair stores 6 and 8, and the selectors `top` and `bottom`
  reduce when they are called. A function that reaches below them with
  `first` and `rest` sees the stored 6 and 8.
- Item 5: a time of day is stored as minutes since midnight, so `before` is
  the integer 710. `make_time(11, 75)` is 735 minutes, and the selectors
  give back 12 and 15: this representation carries extra minutes into the
  hours by itself.
- Item 6: the four products are -3, -4, 6, and 8. The lower bound of the
  product is the smallest of them, and it is not the product of the two
  lower bounds.
- Item 7: a pair is the function `get`, so `p(1)` asks `p` for its rest.
  `q(0)` is the pair `p`, and `q(0)(0)` asks that pair for its first part.

</details>

---

## Looking ahead

Exam 4, this week, covers the higher-order functions of Week 5. There is no
examination next week. Exam 5, in Week 8, covers this week and the next.

A pair holds two values. Next week we chain pairs, so that the rest of one
pair is the next pair, and get a sequence of any length: a **linked list**.
Then we meet the sequences that Python provides, the list, the tuple, the
string, and the range, with the `for` statement to walk through them, and
we process whole sequences at once with `map`, `filter`, and `reduce`.
