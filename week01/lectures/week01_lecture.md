# Week 1 Lecture Notes — Expressions and Functions

> Part I · Elements of Programming · Reading: *Composing Programs* 1.1–1.4;
> *SICP* 1.1.1–1.1.5 and 1.1.8

---

## Student route

- **Core:** evaluate a nested call expression by hand; bind a name to a value;
  define a function with `def` and trace a call to it; tell `return` from
  `print`.
- **Practice:** work through the [Week 1 practice problems](../practice/README.md).
  An examination has four problems, one of each of four levels, and the
  practice problems have the same levels: problems 1–5 are Fundamental, like
  Problem 1 of an examination; problems 6–10 are Standard, like Problem 2;
  problems 11–14 are Intermediate, like Problem 3; and problems 15–16 are
  Challenging, like Problem 4. The minimum is problems 1–10. But
  Problems 3 and 4 of an examination carry 6 of its 10 points, so go on to
  problems 11–16 when you can. Problems 5 and 10 give you code to judge: you
  repair a given function, and you find an argument for which a given
  function is wrong. Every examination has at least one problem in which you
  judge given code or write tests. The [examples](../examples/) are complete
  programs that you can run and change.
- **Supporting ideas:** the inexactness of floating-point numbers, the
  `operator` module, and the exact wording of error messages matter less this
  week than the evaluation rules.
- **Lisp connection:** boxes marked *Lisp connection* show the same idea in
  Scheme, the language of SICP. They explain where the ideas come from. They
  are not examined.

**Examinations.** There is no examination this week. Exam 1, in Week 3, covers
this week and the next one.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Explain what a programmer still has to do when an AI system can write the
   code.
2. Name the three mechanisms of a programming language — primitive
   expressions, means of combination, means of abstraction — and point to
   each in a Python program.
3. Evaluate a nested call expression step by step and draw its expression
   tree.
4. Bind names with assignment and `import` statements, and say what an
   environment is.
5. Define a function with `def`, and trace a call with the substitution model
   and with frames.
6. Distinguish a function that returns a value from one that prints, and
   predict the result of mixing them.
7. Write a function with a docstring and doctests, and run the doctests.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | How does a program describe a computation? | Evaluate nested expressions by hand and draw their trees |
| 2 | How do we name things and build new operations? | Define functions and trace calls with frames |
| 3 | How do we build programs from functions that we can trust? | Write, document, and test small functions |

Each hour mixes explanation and live coding with about 10 minutes of short
exercises called **Try it now**. Work through each one in the same way:

1. predict the result on paper;
2. type the code and run it, or, on the website, press **Check** or **Run the checks**;
3. explain the result with a rule from these notes.

Only the question is visible at first. Open **Reveal solution** after you have
made an attempt. Exercises marked **[Core live]** are done in class; those
marked **[Extension]** are for the lab or for later study.

---

## Hour 1 — Programs describe computations

### 1. Why learn to program now?

An AI system can write a correct-looking program for most small tasks in a few
seconds. Why spend a semester learning to program?

Because typing the code was never the hard part. Three things remain, and they
matter more than before:

1. **Saying exactly what you want.** A request for a program has to settle
   every case: which inputs are allowed, what happens at the boundaries, what
   "correct" means. A vague request gets a confident answer to a different
   question.
2. **Judging whether the result is right.** Generated code usually *looks*
   right. To know whether it *is* right you must read it and predict what it
   does. That takes an accurate model, in your own head, of how a program
   runs.
3. **Taking a large problem apart.** Nobody, human or machine, writes a large
   correct system in one piece. Someone has to choose the parts, give each one
   a clear job, and check each one.

This course trains these three abilities. The book behind it, *Structure and
Interpretation of Computer Programs* (SICP), made the same point in 1985:
"programs must be written for people to read, and only incidentally for
machines to execute."

We use Python because it is a clear notation for computational ideas. It is
also the notation that AI systems write most often, so you need to read it
well. Python is the tool of this course, not its goal.

The rules of the course follow from this. You may practise as much as you
like, with any help you like. The ten examinations are written without AI, so
that they show what *you* understand. The hackathon in Week 14 encourages AI,
because by then you will know enough to direct it.

"Any help" includes an AI system. Such help can train the three abilities,
or it can replace them. Four habits decide which of the two happens.

1. **Write first.** Try a problem yourself before you ask. You learn more
   from an answer that you can compare with your own attempt.
2. **Ask for a test, not for a solution.** "For which input is my program
   wrong?" sends you back to your own program. "Write it for me" gives you
   a program that you did not write and cannot yet judge.
3. **Predict before you run.** When an AI system gives you a program, say
   what it does for two inputs at the boundaries, and only then run it.
   That is the second ability, practised in a minute.
4. **Solve it again tomorrow.** A problem that you solved with help is
   solved when you can do it again the next day, without help. On the
   website, **Start over** gives the empty starter back.

The examinations tell you whether the habits worked. You need not wait for
Exam 1 to find out: the lab of Week 2 is a mock examination.

### 2. The interpreter

The Python interpreter is the program that runs Python code. Its prompt `>>>`
means that Python is waiting. Type an expression and press Enter:

```python
>>> 42
42
>>> 1 + 2
3
```

Python **reads** what you typed, **evaluates** it, **prints** the value, and
waits again. This cycle is the *read-eval-print loop*. In these notes, a line
that starts with `>>>` is something typed into the interpreter, and the line
below it is what Python displays.

**Where do you type?** The grey `>>>` blocks of these notes are text to read.
You type in one of these places:

| What you want to do | On the course website | On your own computer |
|---------------------|-----------------------|----------------------|
| evaluate one expression | the box **Try another expression** of a live figure; the first one is below | the prompt `>>>` |
| call a function that you wrote | the **Interactive prompt** under the editor of an exercise or a practice problem | the prompt `>>>` |
| watch a program run, line by line | **Edit the program** in a live figure that shows frames (from section 6 on) | a file, and a tool such as Python Tutor |

<!-- figure: eval
expr: 1 + 2
-->

The website needs no installation. On your own computer, follow
[SETUP.md](../../SETUP.md): the command `python3` in a terminal starts the
interpreter, and `exit()` leaves it.

> **Lisp connection.** The read-eval-print loop comes from Lisp, the family of
> languages that SICP uses. In Lisp the whole loop can be written as one
> expression, `(loop (print (eval (read))))`, which is where the name comes
> from. In Week 14 you will write such a loop yourself, for a small language
> of your own.

### 3. Expressions: numbers and arithmetic

An **expression** describes a computation. Evaluating an expression produces a
**value**. A number is the simplest kind of expression: it evaluates to
itself. Python has two kinds of numbers that we use from the first day:

- **integers** (`int`), such as `42`, `0`, and `-7`, which are exact and can
  be as large as you like;
- **floating-point numbers** (`float`), such as `3.5` and `0.001`, which have
  a decimal point and limited precision.

Numbers are combined with **operators**:

| Operator | Meaning | Example | Value |
|----------|---------|---------|-------|
| `+` `-` `*` | add, subtract, multiply | `6 * 7` | `42` |
| `/` | divide; the result is always a float | `7 / 2` | `3.5` |
| `//` | floor division: the quotient rounded down | `7 // 2` | `3` |
| `%` | remainder | `7 % 2` | `1` |
| `**` | power | `2 ** 10` | `1024` |

```python
>>> 7 / 2
3.5
>>> 8 / 2
4.0
>>> 7 // 2
3
>>> 7 % 2
1
>>> 2 ** 10
1024
```

Notice `8 / 2`: the operator `/` gives a float even when the division is
exact. When a problem asks for an integer result, use `//`.

Python is not the notation of mathematics. The multiplication sign is never
left out: write `2 * (3 + 4)`, not `2(3 + 4)`. The power is `**`. The sign
`^` is another operation, and Python gives no error for it: `2 ^ 10` is `8`.

The pair `//` and `%` takes a number apart. For a non-negative integer `n`,
`n % 10` is its last digit and `n // 10` is what remains when the last digit
is removed:

```python
>>> 2027 % 10
7
>>> 2027 // 10
202
>>> 2027 // 10 % 10
2
```

You will use this pair again and again: for digits, for clock arithmetic, and
for anything that repeats in a cycle.

**Precedence.** When an expression has several operators, `**` is applied
first, then `*`, `/`, `//`, and `%`, then `+` and `-`. Operators of the same
level are applied from left to right. Only `**` goes from right to left:
`2 ** 3 ** 2` is `2 ** 9`. Parentheses override these rules.

```python
>>> 1 + 2 * 3
7
>>> (1 + 2) * 3
9
>>> 10 - 4 - 3
3
```

<!-- figure: eval
expr: 1 + 2 * 3
expr: (1 + 2) * 3
expr: 10 - 4 - 3
expr: 2 + 3 * 4 ** 2
expr: 2 ** 3 ** 2
-->

> **Supporting.** A float is an approximation, because it is stored in a fixed
> number of binary digits:
>
> ```python
> >>> 0.1 + 0.2
> 0.30000000000000004
> >>> 2 ** 100
> 1267650600228229401496703205376
> ```
>
> Integer arithmetic is exact at any size. To compare a float result with an
> expected value, round it first, for example `round(0.1 + 0.2, 6)`.

#### Try it now [Core live] — predict seven values (3 minutes)

Write down the value of each expression, then check in the interpreter. Pay
attention to whether the value is an `int` or a `float`.

```python
17 // 5
17 % 5
17 / 5
2 + 3 * 4
(2 + 3) * 4
2 * 3 ** 2
20 - 8 - 2
```

<details>
<summary>Reveal solution</summary>

```python
>>> 17 // 5
3
>>> 17 % 5
2
>>> 17 / 5
3.4
>>> 2 + 3 * 4
14
>>> (2 + 3) * 4
20
>>> 2 * 3 ** 2
18
>>> 20 - 8 - 2
10
```

`17` is `3 * 5 + 2`, so the quotient is 3 and the remainder is 2. In
`2 * 3 ** 2` the power is applied before the multiplication. In `20 - 8 - 2`
the subtractions go from left to right: `(20 - 8) - 2`.

</details>

### 4. Call expressions

The most important kind of expression applies a **function** to some
**arguments**. It is called a **call expression**:

```python
>>> max(7.5, 9.5)
9.5
>>> min(3, 8, 5)
3
>>> pow(2, 10)
1024
>>> abs(-3)
3
```

A call expression has two parts: an **operator**, which says which function to
use, and **operands** in parentheses, separated by commas.

```text
     max     (  7.5  ,  9.5  )
   operator    operand operand
```

Python comes with a few built-in functions, such as `max`, `min`, `abs`,
`pow`, and `round`. Many more live in *modules* and must be imported before
use. An `import` statement makes a name from a module available:

```python
>>> from math import sqrt
>>> sqrt(16)
4.0
>>> from operator import add, sub, mul
>>> add(2, 3)
5
>>> mul(2, 3)
6
```

The functions `add`, `sub`, and `mul` do the same work as the signs `+`, `-`,
and `*`. So `add(2, 3)` and `2 + 3` are two ways to write one computation:

```text
     add   (     2    ,    3    )
   operator   operand   operand

      2        +         3
   operand  operator  operand
```

The word *operator* means the same in both: the part that says which function
to use. In a call expression it stands in front; a sign stands between its
operands. (In the `import` line, `operator` is only the name of the module
that holds `add`, `sub`, and `mul`.) We use the function form in the first
two hours because it shows the structure of a computation more plainly. In a
practice problem write `2 + 3`: the names `add` and `mul` exist only after
the `import` line, and a practice problem starts without it.

**Nesting.** An operand can itself be a call expression:

```python
>>> add(mul(2, 3), 4)
10
>>> mul(add(2, mul(4, 6)), add(3, 5))
208
```

There is no limit to the depth of nesting. How does Python know what to do?
It follows one rule.

> **Evaluation rule for call expressions**
>
> 1. Evaluate the operator and the operand subexpressions.
> 2. Apply the function that is the value of the operator to the
>    **arguments** that are the values of the operands.

Step 1 may require evaluating other call expressions, with the same rule. The
rule is defined in terms of itself, and that is why it works at any depth. A
picture makes this clear. Here is the **expression tree** for
`mul(add(2, mul(4, 6)), add(3, 5))`, with the value of each subexpression
written beside it:

```text
                 mul(add(2, mul(4, 6)), add(3, 5))            208
                /               |                \
             mul       add(2, mul(4, 6))   26     add(3, 5)     8
                       /    |      \              /    |   \
                    add     2    mul(4, 6)  24  add    3    5
                                 /   |  \
                              mul    4   6
```

The leaves of the tree are numbers and names of functions. Values flow upward:
each inner node gets its value when its function is applied to the values
below it.

<!-- figure: eval
setup: from operator import add, sub, mul
expr: mul(add(2, mul(4, 6)), add(3, 5))
expr: add(mul(2, 3), 4)
expr: (2 + 4 * 6) * (3 + 5)
error: 2(3 + 4)
-->

The figure also evaluates `(2 + 4 * 6) * (3 + 5)`, the same computation
written with signs: its tree has the same boxes with the same values, 24, 26,
8 and 208. Its last expression is the product 2(3 + 4) as mathematics writes
it. Python reads `2(3 + 4)` as a call expression whose operator is `2`. The
number 2 is not a function, so the evaluation stops with
`TypeError: 'int' object is not callable`. Write `2 * (3 + 4)`.

Two words are easy to mix up. An **operand** is an expression, a piece of the
program text. An **argument** is the value of an operand. In `add(mul(2, 3), 4)`
the first operand is `mul(2, 3)` and the first argument is `6`.

> **Lisp connection.** In Scheme, the same computations are written with the
> operator *inside* the parentheses and no commas:
>
> ```scheme
> (+ (* 2 3) 4)                    ; 10
> (* (+ 2 (* 4 6)) (+ 3 5))        ; 208
> ```
>
> Every combination has the same shape, so there are no precedence rules to
> remember, and an operator can take any number of operands: `(+ 1 2 3 4)`.
> Python's `add(mul(2, 3), 4)` is the same tree with the operator moved in
> front of the parentheses. The two-step evaluation rule above is the rule of
> SICP section 1.1.3.

#### Try it now [Core live] — tree and value (4 minutes)

Draw the expression tree of the expression below and write the value of each
subexpression beside it. How many times is a function applied?

```python
mul(add(2, mul(4, 6)), add(add(3, 5), 7))
```

<details>
<summary>Reveal solution</summary>

```text
            mul(add(2, mul(4, 6)), add(add(3, 5), 7))              390
           /               |                    \
        mul       add(2, mul(4, 6))   26         add(add(3, 5), 7)   15
                  /    |      \                  /       |      \
               add     2    mul(4, 6)  24     add    add(3, 5) 8  7
                            /   |  \                 /   |  \
                         mul    4   6             add    3   5
```

```python
>>> mul(add(2, mul(4, 6)), add(add(3, 5), 7))
390
```

A function is applied five times, once for each call expression in the tree.
This is the Python form of the SICP example `(* (+ 2 (* 4 6)) (+ 3 5 7))`.

</details>

### 5. The three mechanisms of a language

SICP opens with an observation about every powerful programming language. It
has three mechanisms for building complex ideas from simple ones:

| Mechanism | Question it answers | In Python this week |
|-----------|---------------------|---------------------|
| **Primitive expressions** | What are the simplest things? | numbers; built-in functions such as `max` and `add` |
| **Means of combination** | How are compound things built from simpler ones? | operators; nested call expressions |
| **Means of abstraction** | How is a compound thing named and then used as a unit? | assignment; `def` |

Hour 1 covered the first two. The next hour is about the third, which is the
one that makes large programs possible. When you meet a new feature, in Python
or in any other language, ask which of the three it is.

---

## Hour 2 — Names, functions, and environments

### 6. Names and assignment

A value can be given a **name** with an **assignment statement**:

```python
>>> radius = 10
>>> radius
10
>>> 2 * radius
20
>>> from math import pi
>>> pi * radius * radius
314.1592653589793
```

> **Execution rule for assignment statements**
>
> 1. Evaluate the expression to the right of `=`.
> 2. Bind the name to the left of `=` to that value.

An assignment is a **statement**, not an expression. A statement is
*executed*; it has no value, so the interpreter displays nothing after
`radius = 10`. We say that the name `radius` is **bound** to the value `10`.

Names are also bound by `import` statements (`pi`, `sqrt`, `add`) and, as we
will see in a moment, by `def` statements. The memory that keeps track of
names and the values they are bound to is called the **environment**.

**A name is bound to a value, not to an expression.** Predict the last line
before reading it:

```python
>>> x = 2
>>> y = x + 1
>>> x = 10
>>> y
3
```

When `y = x + 1` was executed, the right side was evaluated to `3` and `y` was
bound to `3`. The later statement `x = 10` binds `x` to a new value. It does
not touch `y`. A program is not a spreadsheet: nothing is recalculated.

<!-- figure: trace
view: frames
program:
    x = 2
    y = x + 1
    x = 10
    print(y)
-->

The figure runs the same lines as a program, and a program has no `>>>`. At
the prompt, Python displays the value of every expression for you. In a
program only `print` displays something (section 11), so the last line is
`print(y)`. Try it: press **Edit the program**, change the last line to `y`,
and press **Trace this program**. The line is evaluated, its value is
dropped, and the output stays empty.

**Functions are values too.** A name can be bound to a function, and a name
means whatever it was bound to most recently:

```python
>>> max
<built-in function max>
>>> largest = max
>>> largest(3, 8)
8
>>> largest = 7
>>> largest(3, 8)
Traceback (most recent call last):
  ...
TypeError: 'int' object is not callable
```

After `largest = 7`, the name `largest` is a number, and a number cannot be
called. The same thing happens if you write `max = 7` by accident: `max(3, 8)`
stops working until you restart the interpreter. Choose names that do not
collide with built-in functions.

> **Lisp connection.** In Scheme, a name is bound with `define`:
>
> ```scheme
> (define radius 10)
> (* pi (* radius radius))         ; 314.159...
> ```
>
> SICP calls `define` "our language's simplest means of abstraction", because
> a name lets us refer to the result of a computation without repeating the
> computation.

#### Try it now [Core live] — follow the bindings (3 minutes)

Predict what the last two lines display.

```python
a = 5
b = a * 2
a = b - 3
c = add(a, b)
a
c
```

<details>
<summary>Reveal solution</summary>

```python
>>> a = 5
>>> b = a * 2
>>> a = b - 3
>>> c = add(a, b)
>>> a
7
>>> c
17
```

`b` is bound to `10`. Then `a` is bound to `10 - 3`, which is `7`; the old
value `5` is gone. Finally `c` is bound to `7 + 10`.

</details>

### 7. Defining functions

Assignment names a value. A **`def` statement** names a *computation*. Here is
how to say "to square something, multiply it by itself":

```python
def square(x):
    return mul(x, x)
```

```text
     def  square ( x ) :
      |      |     |
      |      |     formal parameter: a name for the argument
      |      name of the function
      keyword that starts a definition

         return mul(x, x)
           |        |
           |        return expression: its value is the value of the call
           keyword that ends the call
```

The first line is the **header**. The indented lines below it are the
**body**. Python uses the indentation (four spaces) to know where the body
ends, so the spaces are part of the program.

Once defined, `square` is used exactly like a built-in function:

```python
>>> square(21)
441
>>> square(add(2, 5))
49
>>> square(square(3))
81
```

A user-defined function can be used to define another one:

```python
def sum_squares(x, y):
    return add(square(x), square(y))
```

```python
>>> sum_squares(3, 4)
25
```

and that one to define a third:

```python
def f(a):
    return sum_squares(add(a, 1), mul(a, 2))
```

```python
>>> f(5)
136
```

Nothing in the call `square(21)` tells you whether `square` is built into
Python or was defined a minute ago. That is the purpose of abstraction: a
compound operation, once named, is used as if it were primitive.

A `def` statement does not run the body. It creates a function and binds the
name to it, just as an assignment binds a name to a number:

```python
>>> square
<function square at 0x...>
```

The body runs later, each time the function is called.

> **Lisp connection.** These three definitions are the first procedures in
> SICP (section 1.1.4). In Scheme:
>
> ```scheme
> (define (square x) (* x x))
>
> (define (sum-of-squares x y)
>   (+ (square x) (square y)))
>
> (define (f a)
>   (sum-of-squares (+ a 1) (* a 2)))
>
> (f 5)                            ; 136
> ```
>
> The Python and the Scheme correspond part by part: `def` and `define`, the
> name, the parameters, the body. Scheme needs no `return`, because the value
> of the body is the value of the call.

#### Try it now [Core live] — define three functions (5 minutes)

1. Define `cube(x)`, which returns `x` times `x` times `x`.
2. Define `sum_cubes(x, y)` using `cube`.
3. Define `average(x, y)`, which returns the number halfway between `x` and
   `y`.

What do `sum_cubes(1, 2)` and `average(3, 4)` evaluate to?

<details>
<summary>Reveal solution</summary>

```python
def cube(x):
    return mul(x, mul(x, x))

def sum_cubes(x, y):
    return add(cube(x), cube(y))

def average(x, y):
    return (x + y) / 2
```

```python
>>> sum_cubes(1, 2)
9
>>> average(3, 4)
3.5
```

`cube` could also return `x * x * x` or `x ** 3`; a caller cannot tell the
difference. In `average`, the parentheses are necessary: `x + y / 2` would
divide only `y`.

</details>

### 8. What happens in a call: the substitution model

How is `f(5)` evaluated? A first answer is the **substitution model**:

> To apply a user-defined function to arguments, evaluate the return
> expression of the function with each parameter replaced by the
> corresponding argument.

Applying this rule again and again reduces `f(5)` to a number:

```text
f(5)
sum_squares(add(5, 1), mul(5, 2))
sum_squares(6, 10)
add(square(6), square(10))
add(mul(6, 6), mul(10, 10))
add(36, 100)
136
```

<!-- figure: eval
expand: yes
setup: from operator import add, mul
function: square
function: sum_squares
function: f
expr: f(5)
expr: sum_squares(3, 4)
expr: square(square(3))
-->

Read the second and third lines carefully. Before `sum_squares` is applied,
its operands `add(5, 1)` and `mul(5, 2)` are evaluated to `6` and `10`.
Python always evaluates the operands first and then applies the function.
This is called **applicative order**, and it will matter next week.

The substitution model is a way of thinking, and it is enough for the first
nine weeks of this course. It stops being enough when functions begin to
change the values of names (Week 10).

> **Lisp connection.** This trace is the one in SICP section 1.1.5, where the
> substitution model is introduced with `(f 5)`. SICP adds a warning that is
> worth repeating: the model helps us think about a call, but it is not a
> description of how the interpreter really works.

### 9. What happens in a call: frames

So how does the interpreter really work? It does not rewrite the text of the
program. It keeps tables of bindings called **frames**.

- The **global frame** holds the names bound at the top level: by
  assignments, imports, and `def` statements typed directly into the
  interpreter or written at the left margin of a file.
- Each call to a user-defined function gets a **local frame** of its own.

> **Rule for calling a user-defined function**
>
> 1. Create a new local frame.
> 2. In that frame, bind the parameters of the function to the argument
>    values.
> 3. Execute the body of the function. To find the value of a name, look in
>    the local frame first, and then in the global frame.
>
> The value of the return expression is the value of the call. The local
> frame is then no longer needed.

Consider this program:

```python
x = 3

def square(x):
    return mul(x, x)
```

```python
>>> square(add(x, 4))
49
>>> x
3
```

While the body of `square` is being executed, the environment looks like this:

```text
Global frame
    mul      →  built-in function mul
    add      →  built-in function add
    x        →  3
    square   →  function square(x)

Local frame of the call square(7)
    x              →  7
    return value   →  49
```

<!-- figure: trace
view: frames
setup: from operator import add, mul
program:
    x = 3

    def square(x):
        return mul(x, x)

    result = square(add(x, 4))
    print(result)
    print(x)
-->

Where does the return value go? Give it a name, so that you can see it
arrive: `result = square(add(x, 4))`. A call is a part of a line, and that
line cannot finish before the call has returned. In the figure this is line
8. Here it is, moment by moment:

```text
step 4      result = square(add(x, 4))   line 8 is next to run
            result = square(add(3, 4))   x is 3 in the global frame
            result = square(7)           add is built in: no step
steps 5-7   result = ......              line 8 waits for square(7)
step 8      result = 49                  49 takes the call's place
```

The return value goes back to the line that made the call, and takes the
place of the call there. A line that does nothing with the value loses it.

There are two different names `x`. The operand `add(x, 4)` is evaluated in the
global frame, where `x` is `3`, and gives `7`. Inside the body, `x` is found
in the local frame, where it is `7`. The global `x` is still `3` afterwards.

This has an important consequence: **the name of a parameter is the business
of the function alone.** The definitions

```python
def square(x):
    return mul(x, x)

def square(y):
    return mul(y, y)
```

describe the same function. A caller cannot tell them apart and never has to
know which names are used inside.

A name that is not in the local frame is looked up in the global frame. In the
body of `square`, the name `mul` is found there. A function can use a global
name of your own in the same way:

```python
seconds_per_minute = 60

def to_seconds(minutes):
    return minutes * seconds_per_minute
```

```python
>>> to_seconds(5)
300
```

Here `minutes` is local and `seconds_per_minute` is global.

**Every call gets its own frame.** The call `square(square(3))` creates two
frames, one after the other: first one in which `x` is `3`, which returns `9`,
and then one in which `x` is `9`, which returns `81`.

> **Supporting.** The live figures of the course website draw these frames
> for any short program: press **Edit the program**, type your own lines, and
> press **Trace this program**. Without the website, Python Tutor
> (pythontutor.com) does the same. Draw the frames by hand first, then compare.

#### Try it now [Core live] — count the frames (4 minutes)

With `square`, `sum_squares`, and `f` defined as in section 7, the call `f(2)`
is evaluated. How many local frames are created in total? List them in the
order in which they are created, with their bindings and return values.

<details>
<summary>Reveal solution</summary>

Four frames:

| Order | Call | Bindings | Return value |
|-------|------|----------|--------------|
| 1 | `f(2)` | `a → 2` | `25` |
| 2 | `sum_squares(3, 4)` | `x → 3`, `y → 4` | `25` |
| 3 | `square(3)` | `x → 3` | `9` |
| 4 | `square(4)` | `x → 4` | `16` |

```python
>>> f(2)
25
```

The frame of `f` is created first but finishes last, because it has to wait
for `sum_squares`, which has to wait for both calls to `square`. The two
frames of `square` each have their own `x`, and neither is the `x` of
`sum_squares`.

<!-- figure: trace
view: tree
setup: from operator import add, mul
program:
    def square(x):
        return mul(x, x)

    def sum_squares(x, y):
        return add(square(x), square(y))

    def f(a):
        return sum_squares(add(a, 1), mul(a, 2))
run: print(f(2))
run: print(f(5))
-->

</details>

---

## Hour 3 — Functions as abstractions

From here on we write `x * x` instead of `mul(x, x)`. You now know that the two
mean the same thing.

### 10. Functions as black boxes

To use `square` you need to know three things:

- what arguments it takes (one number);
- what kind of value it returns (a number);
- how the two are related (the result is the argument times itself).

You do not need to know *how* it computes the result. Any of these definitions
would do:

```python
def square(x):
    return x * x

def square(x):
    return pow(x, 2)

def square(x):
    return x ** 2
```

A function used in this way is a **black box**, or a **functional
abstraction**. The idea lets us build a program in layers. Suppose we want the
area of a ring: a disc of radius `outer` with a hole of radius `inner`.

```python
def circle_area(radius):
    return pi * square(radius)

def ring_area(outer, inner):
    return circle_area(outer) - circle_area(inner)
```

```python
>>> ring_area(2, 1)
9.42477796076938
```

`ring_area` is written in terms of `circle_area`, which is written in terms of
`square`. Each function can be understood, tested, and repaired on its own.

Compare this with the version that does everything at once:

```python
def ring_area(outer, inner):
    return pi * outer * outer - pi * inner * inner
```

It gives the same value, but it hides an idea (the area of a circle) inside an
expression, and it writes that idea twice. Three habits follow:

- **Each function does one job.** If you need the word "and" to describe a
  function, it is probably two functions.
- **Name the idea.** `circle_area(outer) - circle_area(inner)` reads like the
  explanation you would give to a classmate.
- **Do not repeat yourself.** A formula that appears in two places must be
  corrected in two places.

**Local names.** The body of a function may contain several statements. An
assignment inside a function binds a name in the *local* frame, so it is
invisible outside. Use local names to give intermediate results a meaning:

```python
def distance(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    return sqrt(square(dx) + square(dy))
```

```python
>>> distance(0, 0, 3, 4)
5.0
```

The statements of a body are executed in order, from top to bottom, until a
`return` statement is reached.

#### Try it now [Core live] — build on what exists (5 minutes)

Using `square` and `sqrt`, define `hypotenuse(a, b)`, which returns the length
of the longest side of a right triangle whose other sides have lengths `a` and
`b`. Then rewrite `distance` in one line using `hypotenuse`.

<details>
<summary>Reveal solution</summary>

```python
def hypotenuse(a, b):
    return sqrt(square(a) + square(b))

def distance(x1, y1, x2, y2):
    return hypotenuse(x2 - x1, y2 - y1)
```

```python
>>> hypotenuse(3, 4)
5.0
>>> distance(1, 1, 4, 5)
5.0
```

The second `distance` says what a distance *is*: the hypotenuse of the triangle
formed by the horizontal and vertical differences. Callers of `distance` see
no change.

</details>

### 11. `return` versus `print`

These two functions look almost the same:

```python
def square(x):
    return x * x

def print_square(x):
    print(x * x)
```

In the interpreter they even seem to behave the same:

```python
>>> square(4)
16
>>> print_square(4)
16
```

They are very different. Try to *use* the results:

```python
>>> square(4) + 1
17
>>> result = print_square(4)
16
>>> print(result)
None
>>> result + 1
Traceback (most recent call last):
  ...
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

- `return` hands a value back to the caller, which can go on computing with
  it.
- `print` displays text on the screen for a human to read. That is a **side
  effect**. The value handed back is `None`.

`None` is a special value that means "nothing". A function that finishes
without a `return` statement returns `None`. The interpreter displays the value
of every expression you type, except when the value is `None`. It does so
only at the prompt `>>>`. A program displays nothing but what it prints
(section 6), and the checks of the website do not show even that. To see what
your function returns, call it at the **Interactive prompt** under the editor.

A function whose only job is to return a value computed from its arguments is
a **pure function**: `square`, `add`, `max`. A function that also does
something else, such as displaying text, is a **non-pure function**: `print`,
`print_square`. Pure functions can be nested and combined freely. Non-pure
functions cannot.

Here is the classic test of whether you understand the difference:

```python
>>> print(print(1), print(2))
1
2
None None
```

Use the evaluation rule. The operands are evaluated first. Evaluating
`print(1)` displays `1` and has the value `None`. Evaluating `print(2)`
displays `2` and has the value `None`. Then the outer `print` is applied to
the two arguments `None` and `None`, and displays them.

<!-- figure: eval
expr: print(print(1), print(2))
-->

**In this course, functions return their results.** Use `print` only when a
problem asks for output. The practice problems and the examinations check the
values that your functions return.

Some hidden tests of a practice problem check both things at once. Such a
test is written `result_and_output(square, 4)`. It calls `square(4)` and
reports the value returned and the text printed (`\n` ends a printed line):

```text
expected (16, '')
    returned 16, printed nothing
got (16, '16\n')
    returned 16, but also printed 16
got (None, '16\n')
    printed 16, and returned nothing
```

#### Try it now [Core live] — predict the display (4 minutes)

What does the interpreter display after each of the last four lines?

```python
def double(x):
    return 2 * x

def show_double(x):
    print(2 * x)

double(double(3))
show_double(double(3))
value = show_double(3)
print(double(1), show_double(2))
```

<details>
<summary>Reveal solution</summary>

```python
>>> double(double(3))
12
>>> show_double(double(3))
12
>>> value = show_double(3)
6
>>> print(double(1), show_double(2))
4
2 None
```

The first `12` is a value, displayed by the interpreter. The second `12` is
printed by `show_double`, which returns `None`, so the interpreter adds
nothing. The assignment displays `6` because `show_double` runs; `value` is
then `None`. In the last line the operand `show_double(2)` prints `4` while
the operands are being evaluated, and then `print` displays its two
arguments, `2` and `None`.

</details>

### 12. Documenting and testing a function

A function needs two more things before it is finished: a description for
people, and evidence that it works. Python lets you write both in one place,
the **docstring**, a string in triple quotes on the first line of the body.

```python
def to_celsius(fahrenheit):
    """Return the Celsius temperature for a Fahrenheit temperature.

    >>> to_celsius(212)
    100.0
    >>> to_celsius(32)
    0.0
    """
    return (fahrenheit - 32) * 5 / 9
```

The first line says what the function returns. The lines that start with
`>>>` are examples, written exactly as they would appear in the interpreter.
They are called **doctests**, because Python can run them. If the definition
is saved in a file named `temperature.py`, this command runs every example in
the file and compares the results:

```sh
python3 -m doctest temperature.py
```

No output means that every example gave the expected result. Add `-v` to see
each example as it runs. If an example fails, Python shows what was expected
and what it got. On the website, the button **Run the examples** of a
practice problem does this for the code in the editor.

A useful order of work:

1. Choose the name and the parameters.
2. Write the first line of the docstring: what does the function return?
3. Write the examples, including at least one unusual case (zero, a negative
   number, the largest allowed value).
4. Write the body.
5. Run the doctests.

Steps 2 and 3 come before the body on purpose. They make you decide what the
function should do before you write it. That is the first of the three
abilities from the start of this lecture: saying exactly what you want.

Every practice problem in this course gives you a function with a docstring,
examples, and a place for your code. You work in exactly this cycle.

```text
The problem gives you:
    def half(x):
        """Return one half of x."""
        "*** YOUR CODE HERE ***"
You hand in:
    def half(x):
        """Return one half of x."""
        return x / 2
```

The line with the stars is a string that does nothing. It only marks the
place. Replace the whole line, quotation marks included, with your own
statements, indented like that line. The last one is usually a `return`.
A problem may also list **restrictions**, such as "Do not use `str`". Some
of them name features of later weeks. If you do not know the word, you are
not using it.

#### Try it now [Extension] — write the examples first (5 minutes)

Write the header, docstring, and three doctests for a function
`to_fahrenheit(celsius)` *before* writing the body. Then write the body and
check your examples in the interpreter.

<details>
<summary>Reveal solution</summary>

```python
def to_fahrenheit(celsius):
    """Return the Fahrenheit temperature for a Celsius temperature.

    >>> to_fahrenheit(100)
    212.0
    >>> to_fahrenheit(0)
    32.0
    >>> to_fahrenheit(-40)
    -40.0
    """
    return celsius * 9 / 5 + 32
```

Good examples are easy to check by hand and cover different situations: the
boiling point, the freezing point, and the one temperature at which the two
scales agree. The results are floats because `/` always produces a float.

</details>

### 13. Reading error messages

Everyone who programs sees error messages all day. Read the **last line**
first: it names the kind of error and says what went wrong.

```python
>>> squar(3)
Traceback (most recent call last):
  ...
NameError: name 'squar' is not defined. Did you mean: 'square'?
>>> square(1, 2)
Traceback (most recent call last):
  ...
TypeError: square() takes 1 positional argument but 2 were given
>>> 1 / 0
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

| Error | Usual cause this week |
|-------|-----------------------|
| `NameError` | a misspelled name, or a name used before it was bound; in a practice problem, `add` or `mul` without the `import` line |
| `TypeError` | the wrong number of arguments; `None` used as a number because a function printed instead of returning; a product without `*`, such as `2(x + 1)` |
| `ZeroDivisionError` | a divisor that evaluated to zero |
| `SyntaxError` | a missing colon, comma, or parenthesis; a formula typed as in mathematics, such as `2x + 1`, or `f(x) = x * x` in place of a `def` statement |
| `IndentationError` | a body that is not indented, or indented unevenly |

The last two are reported before the program runs at all, because Python
cannot understand the text:

```python skip
def square(x)
    return x * x
```

```text
  File "<stdin>", line 1
    def square(x)
                 ^
SyntaxError: expected ':'
```

Here the colon at the end of the header is missing. The wording of a message
depends on the version of Python: versions before 3.10 report this error only
as `invalid syntax`, and they do not suggest a correction for a misspelled
name.

**Which line?** The three dots in the sessions above stand for the lines that
say *where*. Here is a whole message. In this program `cube` computes its
result and does not return it:

```text
1  def cube(x):
2      result = x * x * x
3
4  def sum_cubes(x, y):
5      return cube(x) + cube(y)
6
7  print(sum_cubes(1, 2))

Traceback (most recent call last):
  File "<your code>", line 7, in <module>      <- line 7 waits
    print(sum_cubes(1, 2))
          ~~~~~~~~~^^^^^^
  File "<your code>", line 5, in sum_cubes     <- Python stopped here,
    return cube(x) + cube(y)
           ~~~~~~~~^~~~~~~~~                   <- at the marked part
TypeError: unsupported operand type(s) for +: 'NoneType' and 'NoneType'
```

<!-- figure: trace
view: frames
program:
    def cube(x):
        result = x * x * x

    def sum_cubes(x, y):
        return cube(x) + cube(y)
error: print(sum_cubes(1, 2))
start: 12
-->

Read from the bottom. The last line says *what* went wrong. The `File` lines
say *where*: the lowest one is the line at which Python stopped, and the ones
above it are the calls that were waiting, which are the frames of the figure.
`<your code>` is the program in the editor (`<stdin>` is the prompt of a
terminal), and `<module>` is the top level of the program, outside every
function. The line at which Python stopped is not always the line with the
mistake. The figure opens at the step of the error. Go back from there: at
step 8 the frame of `cube(1)` holds `result` 1, and the call returns `None`.
The mistake is in `cube`: it has no `return`.

On the website, a failed test shows only the last line of the message. To
see all of it, type the call of the test at the **Interactive prompt**. Or
press **Edit the program** in this figure and put your own program there.

An error message is not a judgment. It is the fastest information you can
get about the difference between what you meant and what you wrote.

---

## Summary

- A program describes a computation. An **expression** is evaluated to a
  **value**; a **statement** is executed.
- A language has **primitive expressions**, **means of combination**, and
  **means of abstraction**.
- A **call expression** is evaluated by evaluating its operator and operands
  and then applying the function to the arguments. The rule applies to nested
  expressions at any depth, and an expression tree shows how.
- `//` and `%` give the quotient and the remainder; `/` always gives a float.
- An **assignment** evaluates its right side and binds the name to the value.
  A name is bound to a value, never to an expression.
- A **`def` statement** binds a name to a new function. The body runs when the
  function is called.
- A call can be traced by **substitution**, or with **frames**: a new local
  frame binds the parameters to the arguments, and names are looked up in the
  local frame and then in the global frame. Operands are evaluated before the
  function is applied.
- A function is a **black box**. Build programs in layers of small functions
  that each do one job.
- `return` hands a value to the caller; `print` displays text and returns
  `None`.
- A **docstring** with **doctests** says what a function does and checks it.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter in which only this line has been executed:

```python
from operator import add, sub, mul
```

**1.**

```python
add(mul(3, 4), sub(10, 4))
```

**2.**

```python
17 // 5 + 17 % 5
```

**3.**

```python
2 + 3 * 4 ** 2
```

**4.**

```python
a = 5
b = a
a = 7
b
```

**5.**

```python
def double(x):
    return 2 * x

double(double(3)) + double(1)
```

**6.**

```python
def mystery(x):
    print(x + 1)

y = mystery(3)
print(y)
```

**7.**

```python
def square(x):
    return x * x

print(square(3), print(4))
```

**8.**

```python
x = 10

def add_x(y):
    return x + y

add_x(5)
x = 20
add_x(5)
```

<details>
<summary>Reveal answers</summary>

```python
>>> add(mul(3, 4), sub(10, 4))
18
>>> 17 // 5 + 17 % 5
5
>>> 2 + 3 * 4 ** 2
50
```

Item 3: the power first (`16`), then the product (`48`), then the sum.

```python
>>> a = 5
>>> b = a
>>> a = 7
>>> b
5
```

Item 4: `b` was bound to the value `5`. Rebinding `a` does not change `b`.

```python
>>> double(double(3)) + double(1)
14
```

Item 5: `double(3)` is `6`, `double(6)` is `12`, and `double(1)` is `2`.

```python
>>> y = mystery(3)
4
>>> print(y)
None
```

Item 6: `mystery` prints `4` and returns `None`, so `y` is `None`.

```python
>>> print(square(3), print(4))
4
9 None
```

Item 7: the operands are evaluated before `print` is applied. Evaluating the
second operand displays `4`. Then the outer `print` displays `9` and `None`.

```python
>>> x = 10
>>> add_x(5)
15
>>> x = 20
>>> add_x(5)
25
```

Item 8: `x` is not a parameter of `add_x`, so it is looked up in the global
frame each time the body runs. The second call finds the new value.

</details>

---

## Looking ahead

Every function this week computes the same formula for every argument. Next
week's functions make decisions: they test a condition and choose what to
compute. You will also see why `if` cannot be an ordinary function, and the
reason is the rule you learned today: operands are evaluated before a
function is applied.

There is no examination next week. Exam 1, in Week 3, covers this week and the
next one.
