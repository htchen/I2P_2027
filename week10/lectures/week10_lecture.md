# Week 10 Lecture Notes — State and Mutation

> Part IV · Modularity and State · Reading: *SICP* 3.1, 3.2, 3.3.1, and
> 3.3.3; *Composing Programs* 2.2 (Dictionaries), 2.4, and 2.9 (Memoization)

---

## Student route

- **Core:** write a function that keeps a value between its calls, with
  `nonlocal`, and show in an environment diagram where that value lives;
  change a list in place, and tell a change of a list from a new binding of
  a name; tell `is` from `==`, and predict what two names of one list show;
  keep a table in a dictionary; make a tree recursion fast with a memo
  table.
- **Practice:** work through the [Week 10 practice problems](../practice/README.md).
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
  [Make a Linear Function](../../week05/practice/README.md#p04-make-a-linear-function)
  (Week 5, problem 4: a function that returns a function) and
  [Paving a Path](../../week08/practice/README.md#p02-paving-a-path)
  (Week 8, problem 2: a tree recursion that counts). On the website,
  **Start over** gives the empty starter back.
- **Supporting ideas:** the statement `global`, what `+=` does to a list,
  default values that are lists, and the way in which a dictionary finds a
  key are good to have seen. The distinction matters more: an assignment to
  a name binds the name again, and an operation on a list or a dictionary
  changes the object itself.
- **Lisp connection:** boxes marked *Lisp connection* show `set!`,
  `set-car!`, and the tables of SICP chapter 3. They are not examined.

**Examinations.** Exam 7 takes place this week. It covers Week 9: symbolic
computation. The material of this lecture is examined in Exam 8, in Week
12, together with Week 11.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Say why a function with state cannot be described by the substitution
   model, and describe it with an environment diagram.
2. Write a function with local state: a name in the frame of an enclosing
   function that an inner function rebinds with `nonlocal`.
3. Change a list in place, and say which operations change a list and
   which make a new one.
4. Tell identity from equality, predict the effect of a change when two
   names are bound to one list, and copy a list where sharing is not
   wanted.
5. Say what a function does to its arguments, and write both kinds of
   function: one that changes a list, and one that returns a new list.
6. Keep a table in a dictionary: look up, count, and group; and use a set
   to ask whether a value has been seen.
7. Memoize a recursive function with a dictionary, and say why that makes
   a tree recursion fast.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | How can a function remember? | Write accounts and counters with local state, and draw their environment diagrams |
| 2 | What happens when data changes? | Change lists in place, and predict what shared lists show |
| 3 | How does a program keep a table? | Count and group with dictionaries, and give a tree recursion a memo table |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Functions that remember

### 1. The same call, another value

```python
>>> def square(x):
...     return x * x
>>> square(5)
25
>>> square(5)
25
```

Nothing here is surprising, and that is the point. Every function of Weeks
1–9 returns the same value whenever it gets the same arguments. This is
what made the substitution model work: a call could be replaced by its
value, at any time and in any place.

Many things that programs describe are not like that. A bank account that
holds 100 should behave as follows.

```text
>>> withdraw(25)
75
>>> withdraw(25)
50
>>> withdraw(60)
'Insufficient funds'
>>> withdraw(15)
35
```

The expression `withdraw(25)` appears twice, and it has two different
values. So `withdraw` computes its value from more than its argument. It
remembers how much money is left, and every call changes what it
remembers. A value that a computation keeps and changes is called
**state**. The balance is the state of the account.

A first attempt keeps the balance in a global name.

```python
balance = 100

def withdraw(amount):
    """Take amount from the balance and return what is left. (A mistake.)"""
    balance = balance - amount
    return balance
```

```python
>>> withdraw(25)
Traceback (most recent call last):
  ...
UnboundLocalError: cannot access local variable 'balance' ...
```

The message goes on: the local variable `balance` "is not associated with a
value". Why local? The rule of Week 1 says that an assignment statement
binds a name **in the current frame**. Python decides which names are local
when it reads the definition, before any call: a name that the body assigns
to is local, in the whole body. So the frame of `withdraw(25)` has a place
for `balance` from the start, and the place is empty.

```text
Global frame
    balance    100
    withdraw   function withdraw(amount)

withdraw(25)
    amount     25
    balance    no value yet
```

The right-hand side `balance - amount` asks for `balance`. The lookup finds
the empty place in the local frame and stops there, with the error. It goes
on to the global frame only for a name that has no place in the local frame.

<!-- figure: trace
view: frames
program:
    balance = 100

    def remaining(amount):
        return balance - amount

    def withdraw(amount):
        balance = balance - amount
        return balance
run: print(remaining(25))
error: print(withdraw(25))
-->

The figure does not draw the empty place, so it has a second function for
comparison: `remaining(amount)`, whose body is `return balance - amount`.
Lines 4 and 7 evaluate the same expression. The body of `remaining` assigns
nothing to `balance`, so the name is not local there, and the first run
finds the global 100. The second run stops at line 7.

Week 5 met the same wall from the other side. An inner function could
*read* the names of an enclosing function, but an assignment in it would
create a new local name. Changing a name that another frame holds needs a
new statement.

### 2. A frame that keeps the balance

```python
def make_withdraw(balance):
    """Return a function that takes money from an account with the given balance."""
    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return "Insufficient funds"
        balance = balance - amount
        return balance
    return withdraw
```

```python
>>> withdraw = make_withdraw(100)
>>> withdraw(25)
75
>>> withdraw(25)
50
>>> withdraw(60)
'Insufficient funds'
>>> withdraw(15)
35
```

This is the behaviour that we wanted. Two things work together.

First, the frame of the call `make_withdraw(100)` binds `balance` to 100,
and that frame stays after the call has returned, because the function
`withdraw` was created in it (Week 5). Second, the line `nonlocal balance`
changes what an assignment to `balance` means inside `withdraw`.

> **`nonlocal name`**, in the body of a function, says that `name` is not a
> local name of this function. It is the name that an enclosing function
> binds. An assignment to `name` then gives a new value to that binding, in
> the frame where the name already is. The statement creates nothing: if no
> enclosing function binds the name, Python refuses the definition.

*Reading* a name of an enclosing function needs no declaration, as in Week
5. Only assignment needs it, because an assignment would otherwise create a
local name.

Here is the environment after `withdraw(25)` has been called once and is
called a second time.

```text
Global frame
    make_withdraw  →  function make_withdraw(balance)  [parent=Global]
    withdraw       →  function withdraw(amount)  [parent=f1]

f1: make_withdraw(100)  [parent=Global]          (returned)
    balance   75
    withdraw  →  function withdraw(amount)  [parent=f1]

f3: withdraw(25)  [parent=f1]
    amount  25
```

The frame f3 has no `balance`. The name is found in f1, the parent, and the
assignment `balance = balance - amount` replaces the 75 in f1 by 50. Then
f3 goes away, and the 50 stays. The frame f1 is the account: it holds the
state, and only `withdraw` can reach it.

<!-- figure: trace
function: make_withdraw
program:
    withdraw = make_withdraw(100)
run: print(withdraw(25), withdraw(25), withdraw(60))
-->

> **Supporting.** For a name of the global frame the declaration is
> `global balance`. With that line as its first statement, the `withdraw`
> of section 1 works. But then the whole program has one balance, and every
> function can change it. The state of this lecture is *local*: it lives in
> the frame of one call, where only the functions that were created in that
> call can reach it.

### 3. Every call of the maker has its own state

```python
>>> w1 = make_withdraw(100)
>>> w2 = make_withdraw(100)
>>> w1(30)
70
>>> w1(30)
40
>>> w2(30)
70
```

Each call of `make_withdraw` creates a new frame, with a `balance` of its
own. The function `w1` has one of these frames as its parent, and `w2` has
the other. A withdrawal from one account does not touch the other.

```python
>>> w3 = w1
>>> w3(15)
25
>>> w1(5)
20
```

An assignment never copies (Week 1). `w3 = w1` gives a second name to the
function that `w1` names, so both names lead to one account.

Are `w1` and `w2` the same? They were made by the same expression, and at
first no call could tell them apart. But they are two accounts: money that
leaves one does not leave the other. `w1` and `w3` are one account under
two names. With functions that only compute, this question never came up,
because two functions that always return equal values could stand for each
other. With state, *being the same thing* and *being equal at the moment*
are two different ideas. Hour 2 meets them again, with lists.

<!-- figure: trace
function: make_withdraw
program:
    w1 = make_withdraw(100)
    w2 = make_withdraw(100)
    w3 = w1
run: print(w1(30), w2(50), w3(30))
-->

#### Try it now [Core live] — two counters (4 minutes)

```python
def make_counter():
    """Return a function that returns 1, then 2, then 3, and so on."""
    count = 0
    def counter():
        nonlocal count
        count = count + 1
        return count
    return counter
```

Predict each value.

<details>
<summary>Reveal solution</summary>

```python
>>> c1 = make_counter()
>>> c2 = make_counter()
>>> c1()
1
>>> c1()
2
>>> c2()
1
>>> c3 = c1
>>> c3()
3
>>> c1() + c1()
9
>>> c2()
2
```

`c1` and `c2` come from two calls of `make_counter`, so each has a `count`
of its own. `c3` is a second name for the function `c1`. In the sum, the
left call returns 4 and the right call returns 5: the two operands are the
same expression, and they have different values.

</details>

### 4. Several functions, one state

An account needs deposits too. Both operations must work on the same
balance, so both functions are created in the same frame.

```python
def make_account(balance):
    """Return two functions, deposit and withdraw, that share one balance."""
    def deposit(amount):
        nonlocal balance
        balance = balance + amount
        return balance
    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return "Insufficient funds"
        balance = balance - amount
        return balance
    return deposit, withdraw
```

```python
>>> deposit, withdraw = make_account(100)
>>> withdraw(30)
70
>>> deposit(50)
120
>>> withdraw(100)
20
```

`make_account` returns a tuple of two functions, and the multiple
assignment gives each of them a name. Both have the frame of the call
`make_account(100)` as their parent. The balance belongs to neither
function. It belongs to the frame, and the two functions are the only way
to reach it.

<!-- figure: trace
function: make_account
program:
    deposit, withdraw = make_account(100)
run: print(withdraw(30), deposit(50), withdraw(100))
-->

A frame with some state, and a few functions that alone can read and change
it: this is the idea of an **object**. Week 11 gives it a syntax of its
own.

#### Try it now [Core live] — the highest so far (6 minutes)

Write `make_highest(score)`. It returns a function that takes a score and
returns the highest score that it has seen so far. The argument of
`make_highest` is the first score.

```text
>>> highest = make_highest(10)
>>> highest(7)
10
>>> highest(12)
12
>>> highest(11)
12
```

<details>
<summary>Reveal solution</summary>

```python
def make_highest(score):
    """Return a function that takes a score and returns the highest score so far.

    >>> highest = make_highest(10)
    >>> highest(7)
    10
    >>> highest(12)
    12
    >>> highest(11)
    12
    """
    def highest(new):
        nonlocal score
        if new > score:
            score = new
        return score
    return highest
```

```python
>>> first, second = make_highest(0), make_highest(100)
>>> first(50), second(50), first(20)
(50, 100, 50)
```

The parameter `score` of `make_highest` is the state. A parameter is a name
of the frame like any other, so an inner function can rebind it.

</details>

### 5. What state is good for

Games, simulations, and tests need numbers that look random. A function
that returns a new number at every call cannot be a function of its
arguments alone: it must remember where it is in its sequence.

```python
def make_random(seed):
    """Return a function that returns the next number of a fixed sequence.

    The numbers lie between 1 and 2147483646, and they look random.
    """
    def random():
        nonlocal seed
        seed = (seed * 16807) % 2147483647
        return seed
    return random
```

```python
>>> random = make_random(1)
>>> random()
16807
>>> random()
282475249
>>> [random() % 6 + 1 for _ in range(10)]
[6, 3, 5, 3, 1, 3, 6, 2, 1, 6]
```

Every number is computed from the one before it, so the same seed always
gives the same sequence. Numbers of this kind are called *pseudo-random*.
The last line throws a die ten times.

What would this look like without state? The function would take the last
number and return the next one, `next_random(x)`. Every part of the program
that throws a die would have to receive the current number, and to hand the
new one back, through all the functions in between. With state, the die is
a thing of its own. The parts that use it need not know that a seed exists,
and they need not know of each other.

This is what assignment buys: a part of a program can have its own state
that changes with time, like the things that programs describe. An account,
a counter, and a die are each one small function, and the rest of the
program stays as it was.

### 6. What state costs

```python
>>> withdraw = make_withdraw(100)
>>> withdraw(25) + withdraw(25)
125
>>> withdraw = make_withdraw(100)
>>> 2 * withdraw(25)
150
```

For the functions of Weeks 1–9, `f(x) + f(x)` and `2 * f(x)` are the same
number. Here they are not. Three things that we relied on are gone.

**The substitution model.** It replaces a name by its value, everywhere in
the body. For the call `make_withdraw(100)` it would put 100 in place of
`balance`, and the assignment would become `100 = 100 - amount`, which
means nothing. In the substitution model a name stands for a value. Now a
name is a *place* in which a value is kept, and the value can be replaced.
Only the environment model, with its frames, can describe that. Week 5 said
that the two models agree as long as no name is rebound. From now on names
are rebound, and frames are the model.

**Equal expressions with equal values.** `withdraw(25)` is 75 and then 50.
To know the value of a call, it is not enough to read the definition and
the arguments. One must know what happened before.

**Freedom of order.** If `f` and `g` only compute, `f(a) + g(b)` does not
depend on which call runs first. With state it does.

```python
>>> deposit, withdraw = make_account(100)
>>> [withdraw(120), deposit(50)]
['Insufficient funds', 150]
>>> deposit, withdraw = make_account(100)
>>> [deposit(50), withdraw(120)]
[150, 30]
```

Python evaluates the items of a list display from left to right, as it
evaluates operands, so each line has one definite result. But the reader
must now follow *time*: what happened first, and what came after.

> **A pure function** returns a value that depends on its arguments alone,
> and does nothing else: it rebinds no name outside its own frame, changes
> no data, and prints nothing. Everything else that a call does is called a
> **side effect**.

`square` is pure. A function that `make_withdraw` returns is not. Pure
functions can be tested one call at a time, used in any order, and replaced
by their values. So the advice is: keep most functions pure. Use state
where the problem itself has state, keep it in a frame that few functions
can reach, and say in the docstring what a call changes.

#### Try it now [Core live] — the order of two calls (5 minutes)

```python
def make_f():
    """Return a function for the questions below."""
    last = 1
    def f(x):
        nonlocal last
        result = last * x
        last = x
        return result
    return f
```

Predict each value.

<details>
<summary>Reveal solution</summary>

```python
>>> f = make_f()
>>> f(0) + f(1)
0
>>> f = make_f()
>>> f(1) + f(0)
1
>>> f = make_f()
>>> [f(3), f(3), f(2)]
[3, 9, 6]
```

`f` returns its argument times the argument of the call before (1 for the
first call). In `f(0) + f(1)` the call `f(0)` runs first and returns 0, and
then `f(1)` returns 0 times 1. In `f(1) + f(0)` the first call returns 1
and the second returns 0. Addition does not care about the order of its
operands, but the two calls cannot change places.

</details>

> **Lisp connection.** Scheme assigns with the special form `set!`. This is
> `make-withdraw` from SICP section 3.1.1:
>
> ```scheme
> (define (make-withdraw balance)
>   (lambda (amount)
>     (if (>= balance amount)
>         (begin (set! balance (- balance amount))
>                balance)
>         "Insufficient funds")))
> ```
>
> `set!` changes the nearest binding of the name that the environment has,
> so Scheme needs no `nonlocal`. Python needs it because `=` does two jobs:
> it creates a binding, as `define` does, and it changes one, as `set!`
> does. By a convention of Scheme, the name of every procedure that changes
> something ends in `!`, so that a reader sees at once where the pure part
> of a program ends. `begin` evaluates its expressions one after the other
> and returns the value of the last. It had no use before this chapter:
> where nothing changes, evaluating an expression only for what it does
> makes no sense.

---

## Hour 2 — Data that changes

### 7. A list can change

```python
>>> primes = [2, 3, 5, 8]
>>> primes[3] = 7
>>> primes
[2, 3, 5, 7]
>>> primes.append(11)
>>> primes
[2, 3, 5, 7, 11]
```

No second list was made here. The list that `primes` is bound to has
*changed*: one of its items was replaced, and then it grew by one item. A
change of a value is called a **mutation**, and a value that can change is
**mutable**.

Week 7 used lists without ever changing one. `s + t`, `s[1:]`,
`sorted(s)`, and every list comprehension make a *new* list and leave the
old ones as they are. These are the operations that change a list `s`
itself:

| Operation | What it does to the list `s` | Its value |
|---|---|---|
| `s[i] = x` | replaces the item at position `i` by `x` | (a statement) |
| `s.append(x)` | adds `x` at the end | `None` |
| `s.extend(t)` | adds every item of `t` at the end | `None` |
| `s.insert(i, x)` | puts `x` at position `i`; the later items move one place | `None` |
| `s.pop()` | removes the last item | the removed item |
| `s.pop(i)` | removes the item at position `i` | the removed item |
| `s.remove(x)` | removes the first item that is equal to `x` | `None` |
| `del s[i]` | removes the item at position `i` | (a statement) |
| `s.sort()` | puts the items in increasing order | `None` |
| `s.reverse()` | puts the items in the opposite order | `None` |
| `s.clear()` | removes every item | `None` |

```python
>>> letters = ["b", "d"]
>>> letters.insert(0, "a")
>>> letters.extend(["e", "f"])
>>> letters
['a', 'b', 'd', 'e', 'f']
>>> letters.pop()
'f'
>>> letters.remove("d")
>>> del letters[0]
>>> letters
['b', 'e']
```

A method that changes a list returns `None`. Only `pop` returns something:
the item that it took out. This separates the two kinds of operation
clearly, and it sets a trap.

```python
>>> numbers = [3, 1, 2]
>>> result = numbers.sort()
>>> print(result)
None
>>> numbers
[1, 2, 3]
>>> sorted([3, 1, 2])
[1, 2, 3]
```

`numbers.sort()` changes the list and returns `None`. `sorted(numbers)`
returns a new list and changes nothing. The line `s = s.append(x)` is the
most common form of the mistake: it changes the list and then binds `s` to
`None`, so the list is lost.

Compare two lines that look alike.

```python
>>> s = [1, 2]
>>> s = s + [3]          # a new list; the name s is bound to it
>>> s.append(4)          # the same list, one item longer
>>> s
[1, 2, 3, 4]
```

The first line is a new **binding**: it makes a third list and gives it the
name `s`. The second line is a **mutation**: the name stays where it is,
and the list changes. Section 8 shows why the difference matters.

Strings and tuples are *immutable*. They have no operation that changes
them.

```python
>>> word = "cat"
>>> word[0] = "b"
Traceback (most recent call last):
  ...
TypeError: 'str' object does not support item assignment
>>> "b" + word[1:]
'bat'
```

Numbers are immutable too. `x = x + 1` does nothing to the number 5. It
binds `x` to another number.

### 8. Two names, one list

```python
>>> a = [1, 2, 3]
>>> b = a
>>> c = [1, 2, 3]
>>> b.append(4)
>>> a
[1, 2, 3, 4]
>>> c
[1, 2, 3]
```

The list `a` has changed, although no line mentions `a` after the first. In
Week 1 an assignment to one name never touched another name. That is still
true. Here is what differs:

| After `b = a`, the line | What it does | `a` afterwards |
|---|---|---|
| `b = 10` (numbers, Week 1) | binds `b` to another value | unchanged |
| `b = [7]` (lists) | the same: binds `b` to another list | unchanged |
| `b.append(4)` (lists) | no assignment: it changes the list that both names lead to | changed |

An assignment binds a name to a value, and it never copies the value. That
was true in Week 1 too, but a number cannot change, so nobody could see it.
`b = a` gives the list a second name. The line `c = [1, 2, 3]` builds
another list with equal items.

```text
a ──┐
    ├──►  [1, 2, 3, 4]
b ──┘

c ─────►  [1, 2, 3]
```

Python can tell the two situations apart.

```python
>>> a == b, a is b
(True, True)
>>> c.append(4)
>>> a == c, a is c
(True, False)
```

> **`x is y`** is `True` if `x` and `y` are the same object. **`x == y`** is
> `True` if they have equal contents. Two names of one object are equal in
> both ways. Two objects with equal contents are equal with `==` only.

An **object** is a value with an *identity*: it is this list, and not
another one that looks the same. As long as all values were immutable,
identity did not matter. Whether two names were bound to one tuple or to
two equal tuples, no program could see a difference. With mutable values
every program can: change the list through one name, and look at it through
the other. This is the question of the two accounts in Hour 1.

<!-- figure: trace
objects: yes
program:
    a = [1, 2, 3]
    b = a
    c = [1, 2, 3]
    b.append(4)
    c[0] = 10
    d = a[:]
    d.pop()
run: print(a is b, a is c, a is d)
run: b = [7]
-->

The second run of the figure ends with `b = [7]`, the middle row of the
table. At step 8 the names `a` and `b` stand at one list. At step 9 `b`
stands at a new list, and the list of `a` is as it was.

A slice makes a new list, so `a[:]`, the slice of everything, is a *copy*
of the list: a second object with the same items. `list(a)` does the same.

```python
>>> d = a[:]
>>> d == a, d is a
(True, False)
>>> d.pop()
4
>>> a, d
([1, 2, 3, 4], [1, 2, 3])
```

> **Supporting.** Use `is` for objects that can change, where the question
> "one object or two?" has a meaning. For numbers and strings always use
> `==`. Whether two equal numbers are one object is Python's own business,
> and the answer differs from case to case.

#### Try it now [Core live] — one list or two? (5 minutes)

Predict each value.

<details>
<summary>Reveal solution</summary>

```python
>>> p = [1, 2]
>>> q = p
>>> r = p + []
>>> q.append(3)
>>> p
[1, 2, 3]
>>> r
[1, 2]
>>> p = p + [4]
>>> q
[1, 2, 3]
>>> p is q
False
>>> t = [p, p]
>>> t[0].append(5)
>>> t[1]
[1, 2, 3, 4, 5]
>>> t[0] is t[1]
True
```

`q = p` is a second name for the list of `p`, so `q.append(3)` shows in
`p`. `p + []` is a new list. The line `p = p + [4]` builds a new list and
binds `p` to it: from then on `p` and `q` are two lists, and `q` keeps the
old one. The list `t` holds the list of `p` twice, so a change through
`t[0]` shows in `t[1]`.

</details>

### 9. Functions that change their arguments

When a function is called, its parameters are bound to the values of the
arguments. Binding never copies. So a parameter is one more name for the
caller's list, and a function can change that list.

```python
def add_twice(s, x):
    """Add x two times at the end of the list s."""
    s.append(x)
    s.append(x)

def with_two_more(s, x):
    """Return a new list: the items of the list s, and then x two times."""
    return s + [x, x]
```

```python
>>> numbers = [1, 2]
>>> with_two_more(numbers, 9)
[1, 2, 9, 9]
>>> numbers
[1, 2]
>>> add_twice(numbers, 9)
>>> numbers
[1, 2, 9, 9]
```

The call `add_twice(numbers, 9)` displays nothing, because the function
returns `None`. What it did is visible in `numbers`.

<!-- figure: trace
objects: yes
function: add_twice
function: with_two_more
program:
    numbers = [1, 2]
    longer = with_two_more(numbers, 9)
    add_twice(numbers, 5)
run: print(numbers, longer)
-->

A function can change the list of its caller, but it cannot change the
caller's *names*. An assignment to a parameter binds a local name, as it
always did.

```python
def reset_wrong(s):
    """A mistake: the list of the caller stays as it is."""
    s = [0] * len(s)

def reset(s):
    """Replace every item of the list s by 0."""
    for i in range(len(s)):
        s[i] = 0
```

```python
>>> marks = [7, 8, 9]
>>> reset_wrong(marks)
>>> marks
[7, 8, 9]
>>> reset(marks)
>>> marks
[0, 0, 0]
```

`reset_wrong` builds a list of zeros and gives it the local name `s`. Then
the call ends, the frame goes away, and the new list with it. `reset`
assigns to the *positions* of the list, and that changes the list itself.

So a function that takes a list can be one of two kinds, and its docstring
must say which.

- It **changes** the list and returns `None`. Its docstring is a command:
  "Add …", "Replace …", "Remove …". `list.sort` is of this kind.
- It **returns a new value** and leaves its arguments as they are. Its
  docstring begins with "Return …". `sorted` is of this kind.

A function that does both, or one whose docstring does not say, is a source
of mistakes that are hard to find.

> **Supporting.** For a list, `s += t` is not short for `s = s + t`. It
> adds the items of `t` to the list `s` itself, as `s.extend(t)` does. So
> inside a function, `s += [x]` changes the list of the caller, and
> `s = s + [x]` does not. For numbers, strings, and tuples the two forms
> mean the same, because these values cannot change.

> **Supporting.** The default value of a parameter (Week 5) is computed
> once, when the `def` statement is executed, and not at every call. If it
> is a list, all calls share that one list:
>
> ```python
> >>> def collect(x, items=[]):
> ...     items.append(x)
> ...     return items
> >>> collect(1)
> [1]
> >>> collect(2)
> [1, 2]
> ```
>
> This is a function with state, by accident. A default value should be
> immutable: a number, a string, a tuple, or `None`.

#### Try it now [Core live] — reverse in place (8 minutes)

Write `reverse_in_place(s)`. It puts the items of the list `s` in the
opposite order, in the list itself, and returns `None`. Do not use
`reverse`, `reversed`, or a slice. Swap the first item with the last, the
second with the one before the last, and so on. Two items change places in
one statement: `s[i], s[j] = s[j], s[i]`.

<details>
<summary>Reveal solution</summary>

```python
def reverse_in_place(s):
    """Put the items of the list s in the opposite order.

    >>> letters = ["a", "b", "c", "d", "e"]
    >>> reverse_in_place(letters)
    >>> letters
    ['e', 'd', 'c', 'b', 'a']
    >>> empty = []
    >>> reverse_in_place(empty)
    >>> empty
    []
    """
    i, j = 0, len(s) - 1
    while i < j:
        s[i], s[j] = s[j], s[i]
        i, j = i + 1, j - 1
```

```python
>>> pair_of_items = [1, 2]
>>> print(reverse_in_place(pair_of_items))
None
>>> pair_of_items
[2, 1]
```

The two indices walk towards each other, and the loop stops when they meet
or pass. The multiple assignment computes both values on the right before
it changes anything, so no item is lost. The function has no `return`
statement: its work is the change of `s`. No second list is ever made.

<!-- figure: trace
objects: yes
function: reverse_in_place
program:
    letters = list("abcde")
run: reverse_in_place(letters)
-->

</details>

### 10. Lists inside lists

```python
>>> row = [0, 0, 0]
>>> grid = [row, row]
>>> grid[0][0] = 5
>>> grid
[[5, 0, 0], [5, 0, 0]]
```

One assignment, and two rows show it. But `grid` has no two rows. It holds
the same list at both positions, and `grid[0][0] = 5` changed that one
list. The expression `[[0] * 3] * 2` builds the same thing: `*` repeats the
*items* of a list, and the one item here is one row.

A grid needs a new row for every position. A list comprehension evaluates
its first expression once for each item, so it makes one:

```python
>>> grid = [[0] * 3 for _ in range(2)]
>>> grid[0][0] = 5
>>> grid
[[5, 0, 0], [0, 0, 0]]
>>> grid[0] is grid[1]
False
```

<!-- figure: trace
objects: yes
program:
    shared = [[0] * 3] * 2
    shared[0][0] = 5
    grid = [[0] * 3 for _ in range(2)]
    grid[0][0] = 5
run: print(shared, grid)
-->

The same care is needed for copies. A slice copies one list. It does not
copy the lists inside it.

```python
>>> copy = grid[:]
>>> copy is grid, copy[0] is grid[0]
(False, True)
>>> copy[1][1] = 7
>>> grid
[[5, 0, 0], [0, 7, 0]]
>>> separate = [row[:] for row in grid]
>>> separate[1][1] = 0
>>> grid
[[5, 0, 0], [0, 7, 0]]
```

`copy` is a new outer list, but its items are the old rows. `separate` has
new rows as well, and nothing that happens to it shows in `grid`.

#### Try it now [Core live] — shared or separate? (5 minutes)

Predict each value.

<details>
<summary>Reveal solution</summary>

```python
>>> x = [1, 2]
>>> y = [x, x[:], x]
>>> x.append(3)
>>> y
[[1, 2, 3], [1, 2], [1, 2, 3]]
>>> y[0] is y[2], y[0] is y[1]
(True, False)
>>> z = y[:]
>>> z[1].append(4)
>>> y[1]
[1, 2, 4]
>>> z.append(5)
>>> len(y), len(z)
(3, 4)
```

`y` holds the list of `x` at positions 0 and 2, and a copy of it in the
middle. `z = y[:]` copies the outer list alone: `z[1]` and `y[1]` are the
same inner list, so the 4 shows in both. But `z.append(5)` makes `z` itself
longer, and `z` is not `y`.

</details>

### 11. Why change a list at all?

If mutation makes programs harder to follow, why use it? Because some
things cost much less with it.

Week 7 built its results with `result = result + [x]`. Each such step makes
a new list and copies every item that is there already: 1 item, then 2,
then 3. For a result of n items that is about n²/2 copies. `append` puts
one item at the end of the list that exists, so n items cost about n steps.
For a list of 100000 items this is the difference between 5000000000 copies
and 100000 steps.

```python
def squares_up_to(n):
    """Return the list of the squares 1, 4, 9, ... that are at most n."""
    result = []
    k = 1
    while k * k <= n:
        result.append(k * k)
        k = k + 1
    return result
```

```python
>>> squares_up_to(50)
[1, 4, 9, 16, 25, 36, 49]
```

Is `squares_up_to` a pure function? Seen from outside, yes: the same
argument gives an equal list every time, and nothing that existed before
the call is changed. The list that it changes is one that it made itself,
and nobody else has a name for it until the function returns. **Mutation of
an object that a call has made itself, and that it alone can reach, is
harmless.** The care of sections 8–10 is needed where an object has several
names.

In-place operations such as `reverse_in_place` have a second advantage:
they need no second list, which counts when a list is very large.

One more rule saves much trouble.

> **Do not add or remove items of a list while a `for` statement walks over
> that list.** The statement takes the items by position: 0, 1, 2, and so
> on. When the body removes an item, the later ones move one place to the
> front, and the walk passes over one of them without looking at it. Walk
> over a copy, `for x in s[:]`, or build a new list.

> **Lisp connection.** Scheme changes a pair with `set-car!` and
> `set-cdr!`, and SICP section 3.3.1 draws the same pictures of shared
> structure:
>
> ```scheme
> (define x (list 'a 'b))
> (define z1 (cons x x))
> (define z2 (cons (list 'a 'b) (list 'a 'b)))
> (set-car! (car z1) 'wow)
> ```
>
> After the last line, `z1` is `((wow b) wow b)`: its two parts are one
> list. `z2` would show the change in one part only. `eq?` is the `is` of
> Scheme, and `equal?` is `==`. The pairs of our `sicp.py` have no
> operation that changes them, so linked lists in this course stay
> immutable until Week 11 builds them from objects.

---

## Hour 3 — Tables

### 12. Dictionaries

Week 9 kept the values of variables in an association list,
`[("x", 5), ("y", 2)]`, and found a value by walking along the list. A
table from keys to values is needed so often that Python has a type for it.

```python
>>> prices = {"tea": 30, "coffee": 45, "milk": 25}
>>> prices["coffee"]
45
>>> prices["juice"] = 50
>>> prices["tea"] = 35
>>> prices
{'tea': 35, 'coffee': 45, 'milk': 25, 'juice': 50}
>>> len(prices)
4
```

> A **dictionary** is a table of entries `key: value`. `d[key]` is the
> value that belongs to the key. `d[key] = value` changes the entry of the
> key, or adds an entry if the key is new. A key is in the table at most
> once.

A dictionary is mutable, like a list, and everything that Hour 2 said about
two names of one object holds for it. `dict(d)` makes a copy.

```python
>>> "milk" in prices, 45 in prices
(True, False)
>>> prices["water"]
Traceback (most recent call last):
  ...
KeyError: 'water'
>>> prices.get("water", 0)
0
>>> del prices["juice"]
>>> prices
{'tea': 35, 'coffee': 45, 'milk': 25}
```

`in` asks about the *keys*, not about the values. Asking for a key that is
not there is an error. `d.get(key, default)` asks without the risk: it
returns the default value for a missing key, and it does not change the
table. `del d[key]` removes an entry.

A `for` statement walks over the keys, in the order in which they were
added. `d.items()` gives the entries as pairs, and `d.values()` the values
alone.

```python
>>> for name in prices:
...     print(name, prices[name])
tea 35
coffee 45
milk 25
>>> [name for name, price in prices.items() if price < 40]
['tea', 'milk']
>>> sum(prices.values())
105
>>> sorted(prices)
['coffee', 'milk', 'tea']
>>> {name: price * 2 for name, price in prices.items()}
{'tea': 70, 'coffee': 90, 'milk': 50}
```

The last line is a *dictionary comprehension*: like a list comprehension,
with braces, and with `key: value` in front.

Why not keep the association list? The reason is the cost. `lookup` of Week
9 compares the key with one entry after the other, so a table of n entries
needs up to n steps. A dictionary finds a key in about the same short time,
whether it has ten entries or ten million.

> **Supporting.** How can that be? Python computes a number from the key
> itself, called its *hash*, and the number says where in the table the
> entry is kept. So nothing has to be searched. This only works if a key
> never changes: after a change its number would be another one, and the
> entry would be in the wrong place. So a key must be immutable: a number,
> a string, or a tuple of such values. A list cannot be a key.
>
> ```python
> >>> places = {(0, 0): "origin", (1, 0): "east"}
> >>> places[(1, 0)]
> 'east'
> >>> {[1, 0]: "east"}
> Traceback (most recent call last):
>   ...
> TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
> ```
>
> The values of a dictionary may be anything, lists and dictionaries
> included.

### 13. Counting and grouping

How often does each letter occur in a word? The table starts empty, and
every item adds one to its entry.

```python
def tally(items):
    """Return a dictionary that says how often each item occurs in items."""
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts
```

```python
>>> tally("mississippi")
{'m': 1, 'i': 4, 's': 4, 'p': 2}
>>> tally([3, 1, 3, 3])
{3: 3, 1: 1}
```

`counts.get(item, 0)` is the count so far, and 0 for an item that is met
for the first time. Building a Huffman tree in Week 9 began with such a
table of counts, which we wrote down by hand.

<!-- figure: trace
objects: yes
function: tally
run: print(tally("banana"))
-->

The second use of a table is **grouping**: the value of a key is the list
of all items that belong to the key.

```python
def by_first_letter(words):
    """Return a dictionary from each first letter to the list of its words."""
    groups = {}
    for word in words:
        letter = word[0]
        if letter not in groups:
            groups[letter] = []
        groups[letter].append(word)
    return groups
```

```python
>>> by_first_letter(["apple", "bean", "avocado", "cherry", "beet"])
{'a': ['apple', 'avocado'], 'b': ['bean', 'beet'], 'c': ['cherry']}
```

The line `groups[letter] = []` runs once for every new key, so every key
gets a list of its own. Then `append` changes the list that is in the
table. `groups[letter]` is an expression whose value is a list, and a
method can be called on it like on any other list.

#### Try it now [Core live] — where is every letter? (6 minutes)

Write `letter_positions(word)`. It returns a dictionary from each letter of
the string `word` to the list of the positions at which the letter occurs,
in increasing order.

<details>
<summary>Reveal solution</summary>

```python
def letter_positions(word):
    """Return a dictionary from each letter of word to the list of its positions.

    >>> letter_positions("banana")
    {'b': [0], 'a': [1, 3, 5], 'n': [2, 4]}
    >>> letter_positions("")
    {}
    """
    positions = {}
    for i in range(len(word)):
        if word[i] not in positions:
            positions[word[i]] = []
        positions[word[i]].append(i)
    return positions
```

```python
>>> letter_positions("level")["l"]
[0, 4]
```

This is the grouping pattern, with positions as the items. The positions
arrive in increasing order, so each list is in order without any sorting.

</details>

### 14. Sets

```python
>>> seen = {3, 5, 8}
>>> 5 in seen, 4 in seen
(True, False)
>>> seen.add(4)
>>> seen.add(5)
>>> len(seen)
4
>>> set([1, 2, 2, 3, 3, 3]) == {1, 2, 3}
True
>>> {1, 2, 3} | {3, 4} == {1, 2, 3, 4}, {1, 2, 3} & {3, 4}, {1, 2, 3} - {3, 4}
(True, {3}, {1, 2})
```

A **set** holds every element once, and it has no order: it is a
dictionary with keys and without values. Week 9 wrote `is_element`,
`adjoin`, `union`, and `intersection` for sets that were stored as lists,
and counted n steps for a search in an unordered list and about log n in
an ordered one. Python's own sets find an element as a dictionary finds a
key, in about one step. `s.add(x)` is `adjoin` as a mutation, `|` is the
union, `&` the intersection, and `-` the difference.

Like the keys of a dictionary, the elements must be immutable. Because a
set has no order, it has no positions, and no program should depend on the
order in which it is displayed: use `sorted(s)` for a list in order. And
`{}` is the empty dictionary. The empty set is written `set()`.

The typical use of a set is the question "have I seen this before?"

```python
def unique(items):
    """Return the list of the different items, each at its first position."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
```

```python
>>> unique([3, 1, 3, 2, 1, 3])
[3, 1, 2]
>>> len(set("mississippi"))
4
```

With `if item not in result`, every test would walk along the result, and a
list of n different items would cost about n²/2 comparisons. With the set
each test is one step.

### 15. A table of answers

```python
def fib(n):
    """Return the n-th Fibonacci number."""
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

Week 8 counted the calls of this function with `fib_calls`. For `fib(30)`
there are 2692537 of them. The tree of calls is so large because it computes
the same values again and again. `fib(28)` is computed twice, `fib(27)` three
times, and `fib(1)` more than 800000 times. The tree of `fib(6)` shows it on
a small scale: a box with a dashed border is a call that was made before.

<!-- figure: trace
view: tree
function: fib
run: print(fib(6))
run: print(fib(8))
-->

But `fib` is a pure function, so a value that was computed once is right
forever. A table can keep it.

```python
fib_table = {}

def fib_memo(n):
    """Return the n-th Fibonacci number; each value is computed only once."""
    if n < 2:
        return n
    if n not in fib_table:
        fib_table[n] = fib_memo(n - 1) + fib_memo(n - 2)
    return fib_table[n]
```

```python
>>> fib_memo(30)
832040
>>> fib_memo(200)
280571172992510140037611932413038677189525
>>> len(fib_table)
199
```

Storing the results of a function in a table, and looking there before
computing, is called **memoization**; the table is a *memo*. The number
of calls of `fib_memo(n)` grows like n, and not like the Fibonacci numbers
themselves: every value from `fib_memo(2)` up is computed once, and every
other call finds its answer in the table.

<!-- figure: trace
view: tree
setup: fib_table = {}
function: fib_memo
run: print(fib_memo(6))
run: print(fib_memo(8))
-->

Compare the two trees. `fib(6)` makes 25 calls and `fib_memo(6)` makes 11;
for 8 the numbers are 67 and 15. In the second tree every dashed box is a
leaf: a call that was made before finds its value in the table, and calls
nothing.

One detail is worth a second look. `fib_memo` assigns to `fib_table[n]`,
and it has no `global` or `nonlocal` statement. It needs none: the
assignment changes the dictionary, and the name `fib_table` stays bound to
the same dictionary all the time. Reading a name of another frame was
always allowed. This is the difference between a new binding and a
mutation once more.

A table with tuples as keys does the same for a function of two arguments.
Here is the function of Week 8 that counts the ways to write `n` as a sum
of positive integers that are at most `m`.

```python
def count_partitions(n, m):
    """Return the number of ways to write n as a sum of integers from 1 to m."""
    if n == 0:
        return 1
    if n < 0 or m == 0:
        return 0
    return count_partitions(n - m, m) + count_partitions(n, m - 1)
```

```python
>>> count_partitions(6, 4)
9
```

#### Try it now [Core live] — partitions with a memo (7 minutes)

Write `partitions_memo(n, m)`, which returns the same numbers as
`count_partitions(n, m)` and computes the value of every pair `(n, m)` only
once. Keep the values in a dictionary `ways` whose keys are tuples
`(n, m)`.

<details>
<summary>Reveal solution</summary>

```python
ways = {}

def partitions_memo(n, m):
    """Return the number of ways to write n as a sum of integers from 1 to m.

    >>> partitions_memo(6, 4)
    9
    >>> partitions_memo(100, 100)
    190569292
    """
    if n == 0:
        return 1
    if n < 0 or m == 0:
        return 0
    if (n, m) not in ways:
        ways[(n, m)] = partitions_memo(n - m, m) + partitions_memo(n, m - 1)
    return ways[(n, m)]
```

```python
>>> partitions_memo(60, 60)
966467
>>> len(ways) < 100 * 100
True
```

The two base cases stay as they are. The table has at most one entry for
each pair of an `n` up to 100 and an `m` up to 100. `count_partitions(100,
100)` would make more calls than its result, 190569292, because every way
that is counted ends in a call of its own.

</details>

The pattern is the same for every function, so it can be written once, as
a function that takes a function.

```python
def memo(f):
    """Return a function that computes f(x) once for each x, and then remembers."""
    table = {}
    def memoized(x):
        if x not in table:
            table[x] = f(x)
        return table[x]
    return memoized
```

```python
>>> fib = memo(fib)
>>> fib(60)
1548008755920
```

`memo` is a function with local state, like `make_withdraw`: every call of
`memo` has a frame with a table of its own, and `memoized` is the only
function that can reach it.

Why is `fib(60)` fast now? The body of the old function still says
`fib(n - 1) + fib(n - 2)`. But `fib` is a global name, and Python looks a
name up at the moment when it is needed. After the assignment
`fib = memo(fib)`, the name is bound to the memoized function, so the
recursive calls go through the table too. With another name for the
result, `fast_fib = memo(fib)`, they would not: the recursive calls would
go to the old `fib`, which knows of no table, and only a *second* call
`fast_fib(30)` would be answered at once.

Two warnings belong to every memo table.

- **Only a pure function may be memoized.** The table gives back the value
  of an earlier call. For `withdraw` or `random` of Hour 1, that would be
  wrong at the second call.
- **The table costs memory.** It keeps every value that was ever computed.
  Memoization buys time with space.

Inside these limits, a memo is state at its best. It is local, and no
caller can see it: `fib` returns the same value for the same argument as
before, only sooner.

> **Lisp connection.** SICP section 3.3.3 builds tables from pairs, with
> `assoc` to find an entry and `set-cdr!` to change one, and Exercise 3.27
> memoizes with them:
>
> ```scheme
> (define (memoize f)
>   (let ((table (make-table)))
>     (lambda (x)
>       (let ((previously-computed-result (lookup x table)))
>         (or previously-computed-result
>             (let ((result (f x)))
>               (insert! x result table)
>               result))))))
> ```
>
> This is our `memo`, line for line: `let` makes the local table, the
> `lambda` is `memoized`, and `insert!` is `table[x] = …`. The exercise
> asks the question of the paragraph above: `memo-fib` is defined with
> `memoize` so that its recursive calls go through the table, and
> `(memoize fib)` alone would not work.

---

## Summary

- A function has **state** if it keeps a value between its calls and
  changes it. The same call can then have different values at different
  times.
- An assignment binds a name in the current frame. **`nonlocal name`**
  makes an assignment change the binding in the frame of an enclosing
  function instead. That frame stays as long as a function that was
  created in it can be called, and it holds the state.
- Every call of a function such as `make_withdraw` creates a frame of its
  own, so every account has its own balance. Several functions that were
  created in one frame share its state.
- With state the **substitution model** no longer works, and the
  **environment model** takes its place. Equal expressions can have
  different values, and the order of calls matters. A **pure function**
  has no state and no side effects; keep most functions pure.
- Lists are **mutable**: `s[i] = x`, `append`, `pop`, and the other
  operations change a list in place and, except for `pop`, return `None`.
  `s + t`, slices, and comprehensions make new lists.
- An assignment never copies. Two names can be bound to one **object**:
  `is` asks whether two values are the same object, and `==` whether they
  are equal. A change through one name shows through the other. A slice
  copies one list, not the lists inside it.
- A function can change a list that it gets as an argument, but it cannot
  rebind the names of its caller. A function either changes its argument
  and returns `None`, or returns a new value; the docstring says which.
- A **dictionary** is a mutable table from immutable keys to values, with
  fast lookup. `counts[x] = counts.get(x, 0) + 1` counts, and a dictionary
  of lists groups. A **set** is a table of keys alone.
- **Memoization** keeps the results of a pure function in a table. It
  turns the tree recursions of Week 8, with their repeated calls, into
  fast functions, and pays with memory.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
def make_switch():
    on = False
    def press():
        nonlocal on
        on = not on
        return on
    return press

lamp, fan = make_switch(), make_switch()
presses = [lamp(), lamp(), fan(), lamp()]
print(presses)
```

**2.**

```python
def grow(s):
    s = s + [0]
    return len(s)

def stretch(s):
    s.append(0)
    return len(s)

box, crate = [1, 2], [1, 2]
sizes = [grow(box), stretch(crate)]
print(sizes, box, crate)
```

**3.**

```python
first = [1, 2, 3]
second = first
third = first[:]
second[0] = 9
third[1] = 8
print(first, second is first, third == first)
```

**4.**

```python
stack = [4, 1, 3]
got = stack.sort()
top = stack.pop()
print(got, top, stack)
```

**5.**

```python
line = [0, 0]
board = [line] * 2 + [line[:]]
board[0][1] = 6
print(board, board[1] is board[0], board[2] is board[0])
```

**6.**

```python
stock = {"pen": 3, "ink": 0}
stock["pen"] = stock["pen"] - 1
stock["cap"] = stock.get("cap", 0) + 5
print(stock, "ink" in stock, 0 in stock, len(stock))
```

**7.**

```python
seen_at = {}
for place, letter in enumerate("banana"):
    if letter not in seen_at:
        seen_at[letter] = place
print(seen_at, sorted(set("banana")))
```

**8.**

```python
log = []
known = {}

def slow_square(n):
    log.append(n)
    return n * n

def square_once(n):
    if n not in known:
        known[n] = slow_square(n)
    return known[n]

print(square_once(4) + square_once(4) + square_once(3), log, len(known))
```

<details>
<summary>Reveal answers</summary>

The last line of each item displays the following.

```python
>>> print(presses)
[True, False, True, True]
>>> print(sizes, box, crate)
[3, 3] [1, 2] [1, 2, 0]
>>> print(first, second is first, third == first)
[9, 2, 3] True False
>>> print(got, top, stack)
None 4 [1, 3]
>>> print(board, board[1] is board[0], board[2] is board[0])
[[0, 6], [0, 6], [0, 0]] True False
>>> print(stock, "ink" in stock, 0 in stock, len(stock))
{'pen': 2, 'ink': 0, 'cap': 5} True False 3
>>> print(seen_at, sorted(set("banana")))
{'b': 0, 'a': 1, 'n': 2} ['a', 'b', 'n']
>>> print(square_once(4) + square_once(4) + square_once(3), log, len(known))
41 [4, 3] 2
```

- Item 1: each call of `make_switch` has a frame with an `on` of its own.
  The lamp is pressed three times and the fan once, and the fan does not
  care about the lamp.
- Item 2: both functions return 3. `grow` binds its local name `s` to a
  new list of three items, and the list of the caller stays as it is.
  `stretch` changes the list that it was given, and `crate` shows it.
- Item 3: `second` is a second name for the list of `first`, and `third`
  is a copy. The 9 shows in `first`, and the 8 does not. After the two
  changes the copy is no longer equal to the original.
- Item 4: `sort` changes the list and returns `None`. Then `pop` removes
  the last item of the sorted list, which is the largest, and returns it.
- Item 5: `[line] * 2` is the same row twice, and `line[:]` is a copy. One
  assignment changes the row that is at positions 0 and 1.
- Item 6: an assignment to an old key replaces its value, and an
  assignment to a new key adds an entry. `in` looks at the keys: `"ink"`
  is a key, and 0 is only a value.
- Item 7: the table keeps the first position of every letter, because a
  later position finds the key there already. The set has every letter
  once.
- Item 8: the second `square_once(4)` finds 16 in the table, so
  `slow_square` is called twice in all: `log` shows with which arguments.
  Neither function rebinds `log` or `known`, so neither needs a
  declaration.

</details>

---

## Looking ahead

There is no examination next week. Exam 8, in Week 12, covers this week and
the next one.

Look again at `make_account`. A call of it creates a frame with a balance,
and two functions that alone can read and change that balance. Seen from
outside, there is a thing, an account, that has a state and that answers
requests: deposit this, withdraw that. Such a thing is called an
**object**. Next week builds objects first from what we have, a function
with local state that is told by a message what to do. Then Python's
`class` statement gives the same idea a syntax of its own, and lists,
dictionaries, and functions turn out to have been objects all the time.
**Objects and closures** are the subject of Week 11.
