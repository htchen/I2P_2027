# Week 11 Lecture Notes — Objects and Closures

> Part IV · Modularity and State · Reading: *SICP* 2.4.2, 2.4.3, 3.1.1,
> 3.3.1, and 3.3.2; *Composing Programs* 2.3, 2.5, 2.6, and 2.7

---

## Student route

- **Core:** write an object as a function that answers messages; keep the
  functions of several kinds of data in a table of operations; define a
  class with `__init__` and methods, and say what `self` is in a method
  call; say where Python finds an attribute; give a class a display and an
  equality; extend a class by inheritance; build a linked list from
  objects and change it in place.
- **Practice:** work through the [Week 11 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–11 are Standard, like
  Problem 2; problems 12–16 are Intermediate, like Problem 3; and
  problems 17–18 are Challenging, like Problem 4. The minimum is
  problems 1–11. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 12–18 when you can. Problems 19 and 20 do not
  ask for a function from a specification. In problem 19 you write the tests
  that tell a right class from wrong ones (Standard). In problem 20 you read
  several classes that were written from one specification, and you find the
  wrong ones (Standard). The [examples](../examples/) are complete programs
  that you can run and change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions:
  [A Triple Made of Functions](../../week06/practice/README.md#p09-a-triple-made-of-functions)
  (Week 6, problem 9: compound data that is a function) and
  [Horner's Rule](../../week09/practice/README.md#p04-horners-rule) (Week 9,
  problem 4: building an expression with constructors). On the website,
  **Start over** gives the empty starter back.
- **Supporting ideas:** bound methods as values, the underscore of
  private names, `super()`, objects that can be called, and data classes
  are good to have seen. The idea behind them matters more: an object is some
  state together with the functions that work on it, and a dot expression
  finds the function that belongs to the object.
- **Lisp connection:** boxes marked *Lisp connection* show the message
  passing of SICP chapters 2 and 3, where an object is a procedure with
  local state, and the table of operations of section 2.4.3. They are
  not examined.

**Examinations.** There is no examination this week. Exam 8, in Week 12,
covers Week 10 and this week.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Write an object as a function with local state that is told by a
   message what to do, and as a dictionary of functions.
2. Keep the functions of several kinds of data in a table of operations,
   with tagged data and one function that looks an entry up, and say what
   a new kind of data and a new operation cost with a case analysis,
   with objects that dispatch, and with a table.
3. Define a class with `__init__` and methods, create instances of it,
   say what `self` is bound to in a method call, and say where Python
   finds an attribute: in the instance, then in its class, then in the
   base classes.
4. Give a class a display, an equality, and operators with special
   methods, and so turn a data abstraction of Week 6 into a class.
5. Extend a class by inheritance: add a method, override a method, and
   call the method of the base class.
6. Build linked lists and trees from objects, change them in place, and
   build a queue that adds at one end and removes at the other in one
   step each.
7. Translate between a function with local state and an instance of a
   class, and say what the two have in common.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | How can a function be an object? | Write accounts and stacks that answer messages, with a dispatch function and with a dictionary, and a table of operations for tagged data |
| 2 | What does the `class` statement add? | Define classes with attributes, methods, and special methods |
| 3 | How do objects build on each other? | Extend a class by inheritance, and build linked lists and queues from objects |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Objects made of functions

### 1. One function that answers messages

Last week ended with an account that was two functions over one balance.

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
```

It works, but it does not grow well. The caller must know that the first
function of the tuple is the deposit and the second the withdrawal. An
account that can do five things would return five functions, and a program
with three accounts would have fifteen names. The account is one thing, and
we would like one value that stands for it.

SICP's answer is a function that takes a **message**: a value that says
which operation is wanted. For an unknown message the program stops, with
the function `error` of Week 9.

```python
def error(message):
    """Stop the program with the given message."""
    assert False, message

def make_account(balance):
    """Return an account: a function that takes a message and returns what
    answers it."""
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
    def dispatch(message):
        if message == "deposit":
            return deposit
        if message == "withdraw":
            return withdraw
        if message == "balance":
            return balance
        return error("Unknown request: " + message)
    return dispatch
```

```python
>>> acc = make_account(100)
>>> acc("withdraw")(30)
70
>>> acc("deposit")(50)
120
>>> acc("balance")
120
>>> acc("withdraw")(500)
'Insufficient funds'
```

Read `acc("withdraw")(30)` from the left, as `make_adder(3)(4)` was read in
Week 5. The operator is itself a call: `acc("withdraw")` returns the
function `withdraw` of this account. That function is then called with 30.
The message `"balance"` is answered with a number at once, because there
is nothing more to say.

`make_account` now returns one value, the function `dispatch`. Its name
says what it does: it sends each request to the function that handles it.
The three inner functions and the balance stay in the frame of the call
`make_account(100)`, where nothing but `dispatch` can reach them.

```text
Global frame
    make_account  →  function make_account(balance)  [parent=Global]
    acc           →  function dispatch(message)  [parent=f1]

f1: make_account(100)  [parent=Global]          (returned)
    balance   70
    deposit   →  function deposit(amount)  [parent=f1]
    withdraw  →  function withdraw(amount)  [parent=f1]
    dispatch  →  function dispatch(message)  [parent=f1]
```

<!-- figure: trace
function: error
function: make_account
program:
    acc = make_account(100)
run: print(acc("withdraw")(30), acc("deposit")(50), acc("balance"))
-->

This style of programming is called **message passing**, and the thing
that `make_account` returns is called an **object**.

> An **object** has state, and it has operations that read and change that
> state. From outside, the object is used through its operations alone.
> The messages that an object understands are its **interface**.

Compare this with the data abstraction of Week 6. There, the constructor
and the selectors were functions that stood *outside* the data: `numer(x)`
looked into the rational number `x`. Here the operations travel *with* the
data: the account itself knows how to withdraw. The barrier is the same.
What is below it has moved into the object.

```python
>>> a = make_account(100)
>>> b = make_account(100)
>>> a("withdraw")(30)
70
>>> b("balance")
100
>>> c = a
>>> c("balance")
70
```

Every call of `make_account` makes a new object with a state of its own, as
in Week 10. `a` and `b` are two accounts that started equal, and `c` is a
second name for the account `a`. An object has an **identity**: which
object it is does not depend on the values that it holds at the moment.

#### Try it now [Core live] — a stack that takes messages (7 minutes)

A stack is a pile: what was put on it last is taken from it first. Write
`make_stack()`. It returns a function that answers three messages:
`stack("push")` returns a function that takes an item and puts it on the
stack, `stack("pop")` returns a function of no arguments that removes the
top item and returns it, and `stack("size")` returns the number of items.

```text
>>> stack = make_stack()
>>> stack("push")("a")
>>> stack("push")("b")
>>> stack("size")
2
>>> stack("pop")()
'b'
>>> stack("pop")()
'a'
>>> stack("size")
0
```

<details>
<summary>Reveal solution</summary>

```python
def make_stack():
    """Return a stack: a function that answers "push", "pop", and "size"."""
    items = []
    def push(item):
        items.append(item)
    def pop():
        return items.pop()
    def dispatch(message):
        if message == "push":
            return push
        if message == "pop":
            return pop
        if message == "size":
            return len(items)
        return error("Unknown request: " + message)
    return dispatch
```

```python
>>> stack = make_stack()
>>> stack("push")("a")
>>> stack("push")("b")
>>> stack("size")
2
>>> stack("pop")()
'b'
>>> stack("pop")()
'a'
>>> stack("size")
0
```

The state is a list in the frame of `make_stack`. No function needs
`nonlocal`: `append` and `pop` change the list, and the name `items` stays
bound to that one list (Week 10). Nobody outside can reach the list, so
nobody can take an item from the middle of the stack.

</details>

> **Lisp connection.** This is `make-account` from SICP section 3.1.1:
>
> ```scheme
> (define (make-account balance)
>   (define (withdraw amount)
>     (if (>= balance amount)
>         (begin (set! balance (- balance amount))
>                balance)
>         "Insufficient funds"))
>   (define (deposit amount)
>     (set! balance (+ balance amount))
>     balance)
>   (define (dispatch m)
>     (cond ((eq? m 'withdraw) withdraw)
>           ((eq? m 'deposit) deposit)
>           (else (error "Unknown request -- MAKE-ACCOUNT"
>                        m))))
>   dispatch)
>
> ((acc 'withdraw) 50)
> ```
>
> The messages are symbols, and `((acc 'withdraw) 50)` is our
> `acc("withdraw")(50)`. Scheme has no objects of another kind. In SICP
> an object *is* a procedure with local state, and the whole of
> object-oriented programming in chapter 3 is built from `lambda` and
> `set!`.

### 2. A table of answers

Look at `dispatch` again. It is a chain of questions, each of the form
"is the message this string? Then the answer is that function." A table
from strings to functions says the same, and last week gave us tables.

```python
def make_account(balance):
    """Return an account: a dictionary from messages to functions."""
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
    def get_balance():
        return balance
    return {"deposit": deposit, "withdraw": withdraw,
            "balance": get_balance}
```

```python
>>> acc = make_account(100)
>>> acc["withdraw"](30)
70
>>> acc["deposit"](50)
120
>>> acc["balance"]()
120
>>> sorted(acc)
['balance', 'deposit', 'withdraw']
```

The dictionary does the work of `dispatch`: the lookup `acc["withdraw"]`
finds the function, and a wrong message is a `KeyError`. Such a table is
called a **dispatch dictionary**. A new operation is one more inner
function and one more entry, and the last line of the session shows a
second advantage: the object can be asked which messages it understands.

One detail needs care. Why is `"balance"` answered by a function, when
`dispatch` returned the number itself?

```python
>>> def make_broken(balance):
...     def deposit(amount):
...         nonlocal balance
...         balance = balance + amount
...         return balance
...     return {"deposit": deposit, "balance": balance}
>>> broken = make_broken(100)
>>> broken["deposit"](50)
150
>>> broken["balance"]
100
```

A dictionary display evaluates its values when the dictionary is made. The
entry `"balance"` got the number 100, the value of the name at that
moment, and a number does not change. The function `dispatch` looked the
name up again at every call. A function is the way to say "look later":
`get_balance` reads the name `balance` when it is called.

<!-- figure: trace
objects: yes
function: make_account
program:
    acc = make_account(100)
run: print(acc["withdraw"](30), acc["balance"]())
-->

### 3. State in the table

In both versions the state lives in a frame, and the operations are
functions that were created in that frame. There is a third way to put
the same parts together. The state can live in a dictionary, and the
operations can be ordinary global functions that take that dictionary as
their first argument.

```python
def new_account(balance):
    """Return a new account with the given balance."""
    return {"balance": balance}

def deposit(account, amount):
    """Add amount to the balance of the account. Return the new balance."""
    account["balance"] = account["balance"] + amount
    return account["balance"]

def withdraw(account, amount):
    """Take amount from the account, if it holds that much."""
    if amount > account["balance"]:
        return "Insufficient funds"
    account["balance"] = account["balance"] - amount
    return account["balance"]
```

```python
>>> acc = new_account(100)
>>> withdraw(acc, 30)
70
>>> deposit(acc, 50)
120
>>> acc["balance"]
120
>>> other = new_account(5)
>>> withdraw(other, 30)
'Insufficient funds'
```

There is no inner function and no `nonlocal`. The account is a piece of
data that can change, and each function is told which account to work on.
One function `withdraw` serves all accounts, where the closures made a new
`withdraw` for every account.

Here are the three forms side by side.

| Form | The state is | A withdrawal is written |
|---|---|---|
| a function that dispatches | in the frame of the maker | `acc("withdraw")(30)` |
| a dictionary of functions | in the frame of the maker | `acc["withdraw"](30)` |
| a dictionary of state, and functions that take it | in the dictionary | `withdraw(acc, 30)` |

The third form is simple, but it has two weak points. The state is open:
any part of the program can write `acc["balance"] = 1000000`. And the
names `deposit` and `withdraw` are global, so a program that also has
stacks or piggy banks needs other names for *their* operations. Keep the
third form in mind all the same. Hour 2 shows that Python's classes are
this form with a better notation: the first argument, the object that the
function works on, will be called `self`.

#### Try it now [Core live] — what does the table hold? (4 minutes)

Predict what the four lines display.

```python
def make_tally():
    count = 0
    def add():
        nonlocal count
        count = count + 1
        return count
    return {"add": add, "count": count, "read": lambda: count}

tally = make_tally()
```

```text
>>> tally["add"]()
>>> tally["add"]()
>>> tally["count"]
>>> tally["read"]()
```

<details>
<summary>Reveal solution</summary>

```python
>>> tally["add"]()
1
>>> tally["add"]()
2
>>> tally["count"]
0
>>> tally["read"]()
2
```

The entry `"count"` holds the number 0, the value of `count` when the
dictionary was made. The entry `"read"` holds a function, and a function
looks the name up when it is called.

</details>

### 4. Different objects, the same messages

Message passing has a consequence that goes beyond bank accounts. Two
objects of different kinds can understand the same messages, and a program
that sends those messages need not know which kind it is talking to.

```python
def make_circle(radius):
    """Return a circle: a function that answers "area" and "perimeter"."""
    def dispatch(message):
        if message == "area":
            return 3.14159 * radius * radius
        if message == "perimeter":
            return 2 * 3.14159 * radius
        return error("Unknown request: " + message)
    return dispatch

def make_rectangle(width, height):
    """Return a rectangle: a function that answers "area" and "perimeter"."""
    def dispatch(message):
        if message == "area":
            return width * height
        if message == "perimeter":
            return 2 * (width + height)
        return error("Unknown request: " + message)
    return dispatch

def total_area(shapes):
    """Return the sum of the areas of the shapes in the list."""
    return sum([shape("area") for shape in shapes])
```

```python
>>> shapes = [make_rectangle(3, 4), make_circle(1), make_rectangle(2, 2)]
>>> total_area(shapes)
19.14159
>>> [shape("perimeter") for shape in shapes]
[14, 6.28318, 8]
```

`total_area` contains no case analysis. It does not ask "are you a
circle?" It sends the message `"area"`, and each shape answers in its own
way. These objects have no state that changes, and they are objects all
the same: data that carries its operations with it.

Compare this with `deriv` of Week 9, which began with four questions:
`is_number`, `is_variable`, `is_sum`, `is_product`. Every function on
expressions had such a list of cases, and a new kind of expression, such
as a power, meant a new case in every one of them. The two styles divide
the same table in two directions.

| | `"area"` | `"perimeter"` |
|---|---|---|
| **circle** | π r² | 2 π r |
| **rectangle** | w · h | 2 (w + h) |

A function with a case analysis is one *column* of this table: one
operation, with a case for every kind of data. An object that dispatches
is one *row*: one kind of data, with an answer for every operation. With
objects, a new kind of shape is a new row, a new maker, and no existing
function changes. A new operation is a new column, and then every maker
must learn the new message. Neither style is better in general. Programs
whose kinds of data grow, such as shapes in a drawing program, are easier
to extend with objects.

#### Try it now [Core live] — one more shape (5 minutes)

Write `make_square(side)`, a shape that answers `"area"` and
`"perimeter"`. Then say what has to change, and where, if every shape
should also answer the message `"name"` with `"circle"`, `"rectangle"`, or
`"square"`.

<details>
<summary>Reveal solution</summary>

```python
def make_square(side):
    """Return a square: a function that answers "area" and "perimeter"."""
    return make_rectangle(side, side)
```

```python
>>> total_area(shapes + [make_square(3)])
28.14159
>>> make_square(3)("perimeter")
12
```

A square is a rectangle with two equal sides, so the maker of rectangles
does all the work. `total_area` did not change: this is what a new row
costs. For the message `"name"` each of the three makers needs a new
case, and `make_square` can no longer hand the whole work to
`make_rectangle`, whose answer would be `"rectangle"`. That is what a new
column costs. Hour 3 comes back to this problem: a square that is a
rectangle *except* for its name.

</details>

> **Lisp connection.** SICP section 2.4.3 introduces message passing with
> complex numbers. A number is a procedure that is asked for its parts:
>
> ```scheme
> (define (make-from-real-imag x y)
>   (define (dispatch op)
>     (cond ((eq? op 'real-part) x)
>           ((eq? op 'imag-part) y)
>           ((eq? op 'magnitude)
>            (sqrt (+ (square x) (square y))))
>           ((eq? op 'angle) (atan y x))
>           (else
>            (error "Unknown op -- MAKE-FROM-REAL-IMAG" op))))
>   dispatch)
> ```
>
> A second maker, `make-from-mag-ang`, answers the same four messages from
> a magnitude and an angle (Exercise 2.75), and a program that adds two
> complex numbers never learns which of the two it holds. The book calls a
> function with a case analysis an *intelligent operation* and an object
> that dispatches an *intelligent data object*, and Exercise 2.76 asks the
> question of the table above: which style suits a system to which new
> types are often added, and which a system to which new operations are
> often added?

### 5. The table itself

The table of section 4 was a picture on the page. A function with a case
analysis was one column of it, and an object that dispatches was one row.
A program can also hold the table *as a table*. Week 10 gave us the tool:
a dictionary. Its keys are pairs of an operation and a kind of data, and
its values are functions.

The data must then say of which kind it is. Each value gets a label in
front, its **tag**.

```python
def attach_tag(tag, contents):
    """Return a tagged value: the tag, and the contents behind it."""
    return (tag, contents)

def type_tag(datum):
    """Return the tag of a tagged value."""
    return datum[0]

def contents(datum):
    """Return the contents of a tagged value."""
    return datum[1]

def make_circle(radius):
    """Return a circle: a radius with the tag "circle"."""
    return attach_tag("circle", radius)

def make_rectangle(width, height):
    """Return a rectangle: a width and a height with the tag "rectangle"."""
    return attach_tag("rectangle", (width, height))
```

```python
>>> make_circle(1)
('circle', 1)
>>> make_rectangle(3, 4)
('rectangle', (3, 4))
```

The two makers have the names of section 4, and from here on they take
their place. These shapes are plain data again, as the rational numbers
of Week 6 were. They hold no function, and they answer no message. The
functions go into the table.

```python
OPERATIONS = {}

def put(operation, tag, function):
    """Enter the function for an operation and a kind of data into the table."""
    OPERATIONS[(operation, tag)] = function

def get(operation, tag):
    """Return the function for an operation and a kind of data."""
    return OPERATIONS[(operation, tag)]

put("area", "circle", lambda radius: 3.14159 * radius * radius)
put("perimeter", "circle", lambda radius: 2 * 3.14159 * radius)
put("area", "rectangle", lambda sides: sides[0] * sides[1])
put("perimeter", "rectangle", lambda sides: 2 * (sides[0] + sides[1]))
```

One function reads the table, for every operation and for every kind of
data.

```python
def apply_generic(operation, datum, *args):
    """Apply an operation to a tagged value: find the function for its kind
    in the table, and call it with the contents."""
    function = get(operation, type_tag(datum))
    return function(contents(datum), *args)

def area(shape):
    """Return the area of a shape of any kind."""
    return apply_generic("area", shape)

def perimeter(shape):
    """Return the perimeter of a shape of any kind."""
    return apply_generic("perimeter", shape)
```

```python
>>> shapes = [make_rectangle(3, 4), make_circle(1), make_rectangle(2, 2)]
>>> [area(shape) for shape in shapes]
[12, 3.14159, 4]
>>> perimeter(make_circle(1))
6.28318
```

`area` has no cases, and a shape has no `dispatch`. `apply_generic` reads
the tag of the datum, and the tag leads to the function. The data direct
the program, so this style is called **data-directed programming**. The
star in `*args` collects further arguments and hands them on (Week 9). We
need it in a moment.

The figure fills a table with two entries and then asks for an area. Its
two functions have names, so that the picture of the table can show
them, and the picture has room for the beginning of a key only:
`('area', 'c…` is the key `('area', 'circle')`. Follow `apply_generic`.
It takes the tag of the shape, gets the function that the table holds
for that tag, and calls it with the contents. Then choose the second
run: the same `area` and the same `apply_generic` find the other
function.

<!-- figure: trace
objects: yes
function: attach_tag
function: type_tag
function: contents
function: make_circle
function: make_rectangle
function: put
function: get
function: apply_generic
function: area
given: attach_tag, type_tag, contents, make_circle, make_rectangle
program:
    def circle_area(radius):
        return 3.14159 * radius * radius

    def rect_area(sides):
        return sides[0] * sides[1]

    OPERATIONS = {}
    put("area", "circle", circle_area)
    put("area", "rectangle", rect_area)
run: print(area(make_rectangle(3, 4)))
run: print(area(make_circle(1)))
-->

Now let the system grow in both directions. First a new kind of shape:

```python
def make_square(side):
    """Return a square: a side with the tag "square"."""
    return attach_tag("square", side)

put("area", "square", lambda side: side * side)
put("perimeter", "square", lambda side: 4 * side)
```

Then a new operation, for all three kinds:

```python
put("scaled", "circle", lambda radius, k: make_circle(radius * k))
put("scaled", "rectangle",
    lambda sides, k: make_rectangle(sides[0] * k, sides[1] * k))
put("scaled", "square", lambda side, k: make_square(side * k))

def scaled(shape, k):
    """Return a shape of the same kind, k times as large in every direction."""
    return apply_generic("scaled", shape, k)
```

```python
>>> area(make_square(3))
9
>>> scaled(make_rectangle(3, 4), 2)
('rectangle', (6, 8))
>>> area(scaled(make_square(3), 2))
36
```

Count what had to be changed: nothing. The new kind is one constructor and
two entries. The new operation is three entries and one small function.
`area`, `perimeter`, `apply_generic`, and the entries of the other shapes
stand as they were. Here are the three styles side by side.

| | A new kind of data | A new operation |
|---|---|---|
| Functions with a case analysis (Week 9) | a new case in every function | one new function |
| Objects that dispatch (section 4) | one new maker | a new case in every maker |
| A table of operations | new entries | new entries |

With the table, both directions are *additions*. SICP calls such a system
**additive**: it grows by adding parts, and whoever adds a part changes
none of the parts that are there. Two people can add two kinds of shape on
the same day, and neither has to wait for the other.

#### Try it now [Core live] — one more column, one more row (5 minutes)

Add the operation `"corners"` for the three kinds of shape, with a
function `corners(shape)`: a circle has 0 corners, and a rectangle and a
square have 4. Then add the kind `"triangle"`. `make_triangle(a, b, c)`
makes a triangle from its three sides, and the table gets the operations
`"perimeter"` and `"corners"` for it. Which of the existing lines did you
change? What does `area(make_triangle(3, 4, 5))` do?

<details>
<summary>Reveal solution</summary>

```python
put("corners", "circle", lambda radius: 0)
put("corners", "rectangle", lambda sides: 4)
put("corners", "square", lambda side: 4)

def corners(shape):
    """Return the number of corners of a shape of any kind."""
    return apply_generic("corners", shape)

def make_triangle(a, b, c):
    """Return a triangle: three sides with the tag "triangle"."""
    return attach_tag("triangle", (a, b, c))

put("perimeter", "triangle", lambda sides: sum(sides))
put("corners", "triangle", lambda sides: 3)
```

```python
>>> kinds = [make_circle(1), make_square(2), make_triangle(3, 4, 5)]
>>> [corners(shape) for shape in kinds]
[0, 4, 3]
>>> perimeter(make_triangle(3, 4, 5))
12
>>> area(make_triangle(3, 4, 5))
Traceback (most recent call last):
  ...
KeyError: ('area', 'triangle')
```

No existing line was changed. The last call stops, because nobody has
entered an area for triangles. The table has a hole, and nothing said so
when the triangle was added.

</details>

So the table has its price.

- **A hole shows only when the program runs into it.** A case analysis
  stands in one place, and a reader can see which cases it has. The
  entries of a table may be spread over many files.
- **The table is state that the whole program shares** (Week 10). Any line
  may call `put`, and a second `put` with the same key replaces the first
  entry without a word.

Python itself is built in this way. Every value carries its kind, and the
kind holds the functions. In `3 + 4` and in `"ab" + "cd"` the same `+`
leads to two different functions, and Python finds the right one by the
kind of the operand. Python's word for the kind of a value is its
*class*. A class holds one row of the table, the functions for one kind
of data, and the next hour shows the statement that writes such a row.

> **Lisp connection.** This is SICP section 2.4.3, *Data-Directed
> Programming and Additivity*. The book takes `put` and `get` as given and
> writes the one procedure that reads the table:
>
> ```scheme
> (define (apply-generic op . args)
>   (let ((type-tags (map type-tag args)))
>     (let ((proc (get op type-tags)))
>       (if proc
>           (apply proc (map contents args))
>           (error
>             "No method for these types -- APPLY-GENERIC"
>             (list op type-tags))))))
>
> (define (real-part z) (apply-generic 'real-part z))
> ```
>
> Its example is a complex number in two representations, each written by
> a different person. Each of the two *installs* a package of entries, and
> neither reads the code of the other. `apply-generic` looks at the tags
> of all its arguments, so an operation on two numbers of different kinds
> can have an entry of its own. The book draws the table with the
> operations at the side and the types at the top, so its rows are our
> columns. Exercise 2.73 puts the `deriv` of Week 9 into such a table,
> with the operator of an expression as its tag, and a practice problem of
> this week does the same.

---
## Hour 2 — Classes

### 6. The class statement

Python has a statement of its own for making objects. Here is the account
once more.

```python
class Account:
    """A bank account with a balance."""
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, amount):
        self.balance = self.balance + amount
        return self.balance
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds"
        self.balance = self.balance - amount
        return self.balance
```

```python
>>> acc = Account(100)
>>> acc.withdraw(30)
70
>>> acc.deposit(50)
120
>>> acc.balance
120
>>> acc.withdraw(500)
'Insufficient funds'
```

Three new words describe what happened.

> A **class** is a kind of object. A `class` statement creates a class and
> binds its name, as `def` creates a function and binds its name. The
> functions that are defined in the body of the class are its **methods**.
>
> An **instance** is one object of that kind. Calling the class, as in
> `Account(100)`, creates a new instance.
>
> An **attribute** is a name that belongs to an object. The **dot
> expression** `acc.balance` has the value of the attribute `balance` of
> the object `acc`.

**Creating an instance.** The call `Account(100)` does three things.

1. Python makes a new object, an instance of `Account`, with no attributes.
2. Python calls the method `__init__` of the class. The new object is the
   first argument, and 100 is the second. So `self` is bound to the new
   object and `balance` to 100, and the body `self.balance = balance`
   gives the object its first attribute.
3. The value of the call `Account(100)` is the new object.

A name with two underscores at each end, such as `__init__`, belongs to a
method that Python itself calls at a certain moment. `__init__` is called
when an instance is created. Its work is to *init*ialize the object: to
give it its first state.

**Calling a method.** The call `acc.withdraw(30)` does two things.

1. Python looks for the name `withdraw`. The object `acc` has one
   attribute, `balance`, so Python looks in the class of `acc`, and finds
   the function `withdraw(self, amount)` there.
2. Python calls that function with `acc` as its first argument and 30 as
   its second.

```python
>>> acc.withdraw(20)
100
>>> Account.withdraw(acc, 20)
80
```

The two calls do the same work. The first is the usual way to write it:
the object stands in front, as the receiver of a message, and Python
passes it on as the first argument. `self` is no special word of the
language. It is the name that Python programmers give to the first
parameter of every method: the object that the method works on.

So a method has one parameter more than its call has arguments in the
parentheses:

```text
you write     acc.deposit(50)
              1 argument
Python calls  Account.deposit(acc, 50)
              2 arguments
the header    def deposit(self, amount):
              2 parameters
```

A header without `self`, such as `def deposit(amount):`, has one parameter
too few. Python still passes two arguments, the object in front of the dot
and 50, and says so:
`TypeError: Account.deposit() takes 1 positional argument but 2 were given`.
You can try it in the figure of this section, further down: press **Edit
the program**, take `self` out of the header of `deposit`, and press
**Trace this program**.

This is the third form of Hour 1, with a notation of its own.

| A dictionary of state, and functions | A class |
|---|---|
| `acc = new_account(100)` | `acc = Account(100)` |
| `account["balance"]` | `self.balance` |
| `withdraw(acc, 30)` | `acc.withdraw(30)` |
| the functions are global names | the functions are names of the class |

The last row is what the class adds. `withdraw` is not a global name any
more. A class `Stack` may have a method `pop` and a class `Balloon` too,
and `x.pop()` finds the right one, because Python looks in the class of
`x`.

```python
>>> a = Account(100)
>>> b = Account(100)
>>> a.withdraw(30)
70
>>> b.balance
100
>>> c = a
>>> c.balance
70
>>> a is c, a is b
(True, False)
```

Every call of the class makes a new instance with attributes of its own,
as every call of `make_account` made a new frame. `a` and `b` are two
accounts, and `c` is a second name for the account `a`.

<!-- figure: trace
objects: classes
class: Account
program:
    a = Account(100)
    b = Account(100)
    c = a
run: print(a.withdraw(30), b.deposit(5), c.balance)
-->

Step through the figure. The row that begins with *class Account* is the
class, with its three functions. Each call of the class adds a row for a
new object, and `__init__` gives it its `balance`. The names `a` and `c`
stand at one row. In the frame of `withdraw`, `self` is one more name for
that object.

> **Supporting.** An attribute can be read and assigned from outside:
> `acc.balance = 1000000` is allowed. Python does not lock the state of an
> object, as the frame of `make_account` did. It relies on a convention:
> an attribute whose name begins with an underscore, such as `_balance`,
> is meant for the methods of the class alone, and a program that touches
> it from outside does so at its own risk.

#### Try it now [Core live] — a stack as a class (6 minutes)

Write the stack of Hour 1 as a class `Stack`, with the methods
`push(item)`, `pop()`, and `size()`.

```text
>>> stack = Stack()
>>> stack.push("a")
>>> stack.push("b")
>>> stack.size()
2
>>> stack.pop()
'b'
>>> stack.size()
1
```

<details>
<summary>Reveal solution</summary>

```python
class Stack:
    """A pile of items: the item that was pushed last is popped first."""
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop()
    def size(self):
        return len(self.items)
```

```python
>>> stack = Stack()
>>> stack.push("a")
>>> stack.push("b")
>>> stack.size()
2
>>> stack.pop()
'b'
>>> stack.size()
1
```

`__init__` takes no argument besides `self`, so the class is called with
none: `Stack()`. The list is made in `__init__`, once for every instance,
so that every stack has a list of its own. Inside a method, another method
of the same object would be called through `self`, as in `self.size()`.

</details>

### 7. Where Python finds an attribute

A class can have attributes too. A name that is bound in the body of the
class, outside the methods, belongs to the class.

```python
class Account:
    """A bank account with a balance. All accounts earn the same interest."""
    interest = 0.02
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, amount):
        self.balance = self.balance + amount
        return self.balance
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds"
        self.balance = self.balance - amount
        return self.balance
    def add_interest(self):
        return self.deposit(self.balance * self.interest)
```

```python
>>> a = Account(100)
>>> b = Account(200)
>>> a.interest, b.interest
(0.02, 0.02)
>>> Account.interest = 0.03
>>> a.interest, b.interest
(0.03, 0.03)
```

Neither `a` nor `b` has an attribute `interest`. There is one value, in
the class, and both instances find it there. A change of the class
attribute is seen through every instance at once.

> **The value of `obj.name`.** Python looks for `name`
>
> 1. in the object `obj` itself, among the attributes of the instance;
> 2. then in the class of `obj`.
>
> If the value that is found in the class is a function, the result is a
> **bound method**: the function together with `obj`, which will be its
> first argument.
>
> **The assignment `obj.name = value`** binds `name` in the object `obj`
> itself. It never looks further.

```python
>>> a.interest = 0.1
>>> a.interest, b.interest, Account.interest
(0.1, 0.03, 0.03)
>>> a.add_interest(), b.add_interest()
(110.0, 206.0)
```

The assignment gave the instance `a` an attribute of its own. From then on
the lookup for `a.interest` stops at step 1. The class and the instance
`b` are as before.

<!-- figure: trace
objects: classes
class: Account
given: __init__
program:
    a = Account(100)
    b = Account(200)
    Account.interest = 0.03
    a.interest = 0.1
run: print(a.interest, b.interest, Account.interest)
run: print(a.add_interest(), b.add_interest())
-->

This rule is the rule for names in frames once more. A name is looked up
in the current frame and then in its parent, and an assignment binds in
the current frame. An attribute is looked up in the instance and then in
its class, and an assignment binds in the instance. The class is to its
instances what the global frame is to the frames of calls: the place for
what all of them share.

Methods are found by the same rule: they are attributes of the class whose
values are functions.

```python
>>> Account.withdraw
<function Account.withdraw at 0x...>
>>> b.withdraw
<bound method Account.withdraw of <__main__.Account object at 0x...>>
>>> take = b.withdraw
>>> take(6)
200.0
```

`Account.withdraw` is a plain function of two parameters. `b.withdraw` is
that function with its first argument filled in. It is a value like any
other, and it can be given a name and called later.

One warning follows from the rule. A class attribute that is a *list* is
one list for all instances.

```python
>>> class Basket:
...     items = []
...     def add(self, item):
...         self.items.append(item)
>>> mine = Basket()
>>> yours = Basket()
>>> mine.add("pear")
>>> yours.items
['pear']
```

`self.items` finds no attribute in the instance, so it finds the list of
the class, and `append` changes that list. No assignment to `self.items`
ever happens, so no basket ever gets a list of its own. State that belongs
to one object is created in `__init__`, with `self.items = []`.

<!-- figure: trace
objects: classes
program:
    class Basket:
        items = []
        def add(self, item):
            self.items.append(item)

    mine = Basket()
    yours = Basket()
    mine.add("pear")
run: print(yours.items)
-->

The picture shows where the list is. Both baskets are objects with no
attributes at all, and the one list hangs on the class.

#### Try it now [Core live] — instance or class? (5 minutes)

Predict what each line displays.

```python
class Dog:
    legs = 4
    def __init__(self, name):
        self.name = name
    def speak(self):
        return self.name + " says woof"

rex = Dog("Rex")
fido = Dog("Fido")
```

```text
>>> rex.speak()
>>> Dog.speak(fido)
>>> rex.legs = 3
>>> rex.legs, fido.legs, Dog.legs
>>> Dog.legs = 5
>>> rex.legs, fido.legs
>>> fido.name = "Bello"
>>> fido.speak()
```

<details>
<summary>Reveal solution</summary>

```python
>>> rex.speak()
'Rex says woof'
>>> Dog.speak(fido)
'Fido says woof'
>>> rex.legs = 3
>>> rex.legs, fido.legs, Dog.legs
(3, 4, 4)
>>> Dog.legs = 5
>>> rex.legs, fido.legs
(3, 5)
>>> fido.name = "Bello"
>>> fido.speak()
'Bello says woof'
```

`rex.legs = 3` binds `legs` in the instance `rex`. After that, `rex.legs`
is found in the instance, and a change of the class attribute no longer
shows through `rex`. It still shows through `fido`, which has no `legs` of
its own. `self.name` in `speak` is looked up when the method runs, so the
dog answers with its new name.

</details>

### 8. Objects that display and compare themselves

Week 6 built rational numbers from a constructor and two selectors,
`make_rat`, `numer`, and `denom`, and wrote `add_rat`, `mul_rat`,
`equal_rat`, and `print_rat` above that barrier. As a class, the type
starts like this.

```python
from math import gcd

class Rational:
    """A rational number numer/denom, kept in lowest terms."""
    def __init__(self, numer, denom):
        if denom < 0:
            numer, denom = -numer, -denom
        g = gcd(numer, denom)
        self.numer = numer // g
        self.denom = denom // g
```

```python
>>> half = Rational(2, 4)
>>> half.numer, half.denom
(1, 2)
>>> half
<__main__.Rational object at 0x...>
>>> half == Rational(1, 2)
False
```

The first two lines are fine: `__init__` does the work of `make_rat`, and
the attributes do the work of the selectors. The last two are
disappointing. Python displays an object that it knows nothing about with
the name of its class and its place in the memory, and it compares two
such objects with `is`: they are equal only if they are one object.

Both behaviours can be defined, with two more methods whose names have the
double underscores.

```python
class Rational:
    """A rational number numer/denom, kept in lowest terms."""
    def __init__(self, numer, denom):
        if denom < 0:
            numer, denom = -numer, -denom
        g = gcd(numer, denom)
        self.numer = numer // g
        self.denom = denom // g
    def __repr__(self):
        return f"Rational({self.numer}, {self.denom})"
    def __str__(self):
        return f"{self.numer}/{self.denom}"
    def __eq__(self, other):
        return self.numer == other.numer and self.denom == other.denom
```

```python
>>> half = Rational(2, 4)
>>> half
Rational(1, 2)
>>> print(half)
1/2
>>> [Rational(6, -8), Rational(0, 5)]
[Rational(-3, 4), Rational(0, 1)]
>>> half == Rational(1, 2)
True
>>> half is Rational(1, 2)
False
```

> **`__repr__(self)`** returns the string that Python displays for the
> object, at the prompt and inside a list. By convention it looks like an
> expression that would make the object again.
>
> **`__str__(self)`** returns the string that `print` and `str` use: the
> text for the reader of the output. A class without `__str__` is printed
> with its `__repr__`.
>
> **`__eq__(self, other)`** returns what `self == other` should be. Python
> calls it for the operator `==`.

Identity and equality are now two different questions for our objects, as
they are for lists (Week 10). `half == Rational(1, 2)` asks `__eq__`, which
compares the parts. `half is Rational(1, 2)` asks whether the two are one
object, and no method can change that answer.

### 9. Operators are methods

Week 6 added two rational numbers with `add_rat(x, y)`. With one more
method, they can be added with `+`.

```python
class Rational:
    """A rational number numer/denom, kept in lowest terms."""
    def __init__(self, numer, denom):
        if denom < 0:
            numer, denom = -numer, -denom
        g = gcd(numer, denom)
        self.numer = numer // g
        self.denom = denom // g
    def __repr__(self):
        return f"Rational({self.numer}, {self.denom})"
    def __str__(self):
        return f"{self.numer}/{self.denom}"
    def __eq__(self, other):
        return self.numer == other.numer and self.denom == other.denom
    def __add__(self, other):
        return Rational(self.numer * other.denom + other.numer * self.denom,
                        self.denom * other.denom)
    def __mul__(self, other):
        return Rational(self.numer * other.numer, self.denom * other.denom)
```

```python
>>> half = Rational(1, 2)
>>> third = Rational(1, 3)
>>> half + third
Rational(5, 6)
>>> half * third
Rational(1, 6)
>>> half + third * half + half
Rational(7, 6)
>>> half + third == Rational(10, 12)
True
>>> print(half * half, "of the cake")
1/4 of the cake
```

When Python evaluates `half + third`, it calls `half.__add__(third)`. The
operator is a message to its left operand. The rules of precedence stay as
they are: in the third line the product is computed first.

<!-- figure: trace
setup: from math import gcd
class: Rational
given: __init__, __repr__, __str__
program:
    half = Rational(1, 2)
    third = Rational(1, 3)
run: print(half + third * half)
run: print(half * half == third)
-->

| You write | Python calls |
|---|---|
| `Rational(1, 2)` | `__init__(self, 1, 2)` on a new object |
| `x` at the prompt, `repr(x)` | `x.__repr__()` |
| `print(x)`, `str(x)` | `x.__str__()`, or `x.__repr__()` if there is none |
| `x == y` | `x.__eq__(y)` |
| `x + y`, `x - y`, `x * y` | `x.__add__(y)`, `x.__sub__(y)`, `x.__mul__(y)` |
| `x < y` | `x.__lt__(y)` |
| `len(x)` | `x.__len__()` |
| `x[i]` | `x.__getitem__(i)` |
| `item in x` | `x.__contains__(item)` |

Methods with such names are called **special methods**. They are the way
in which a class of ours joins the notation of the language.

The table also says something about the values that we have used since
Week 1.

```python
>>> (3).__add__(4)
7
>>> "abc".__len__()
3
>>> [1, 2, 3].__contains__(2)
True
>>> numbers = [3, 1, 2]
>>> numbers.sort()
>>> numbers
[1, 2, 3]
```

Numbers, strings, and lists are objects, and `int`, `str`, and `list` are
their classes. `3 + 4` is a message to 3. `numbers.sort()` is a method
call of exactly the kind that this hour defined: Python finds `sort` in
the class `list` and calls it with `numbers` as the first argument. The
dot of Week 7 was this dot all the time.

Compare the class with the program of Week 6. The parts are the same: a
constructor (`__init__`), two selectors (the attributes), and operations
that are written in terms of them. The abstraction barrier is still
there. Code outside the class adds and multiplies, and only the methods
know that a rational number is two integers in lowest terms. What has
changed is the place: everything that belongs to the type is now inside
one statement, under one name.

> **Supporting.** A class that defines `__eq__` loses a property that
> every object has by default: its instances cannot be elements of a set
> or keys of a dictionary any more, and `{half}` is a `TypeError`. A key
> must have a number that never changes, its *hash*, and equal keys must
> have equal numbers; Python cannot know such a number for a new kind of
> equality. A class gets it back with a method `__hash__`, which this
> course does not need.

#### Try it now [Core live] — vectors with operators (7 minutes)

Write a class `Vector` for vectors in the plane. `Vector(3, 4)` has the
attributes `x` and `y`. Give it a display of the form `Vector(3, 4)`, an
equality, the operator `+` for the sum of two vectors, and a method
`length()`.

```text
>>> v = Vector(3, 4)
>>> v + Vector(1, -4)
Vector(4, 0)
>>> v + v == Vector(6, 8)
True
>>> v.length()
5.0
```

<details>
<summary>Reveal solution</summary>

```python
class Vector:
    """A vector in the plane."""
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def length(self):
        return (self.x * self.x + self.y * self.y) ** 0.5
```

```python
>>> v = Vector(3, 4)
>>> v + Vector(1, -4)
Vector(4, 0)
>>> v + v == Vector(6, 8)
True
>>> v.length()
5.0
```

`__add__` returns a new vector and leaves both operands as they are, as
`+` does for numbers. A method that changed `self` instead would surprise
everybody who writes `v + w`.

</details>

---
## Hour 3 — Objects that build on each other

### 10. Inheritance

A bank also has checking accounts. A checking account is an account in
every way but one: each withdrawal costs a fee of 1. Copying the class
`Account` and changing one method would work, and from then on every
correction would have to be made twice. Python lets us say only what is
different.

```python
class CheckingAccount(Account):
    """An account that charges a fee for every withdrawal."""
    fee = 1
    def withdraw(self, amount):
        return Account.withdraw(self, amount + self.fee)
```

```python
>>> ch = CheckingAccount(100)
>>> ch.deposit(20)
120
>>> ch.withdraw(30)
89
>>> ch.balance
89
```

The name in parentheses is the **base class**. `CheckingAccount` is a
**subclass** of `Account`: it **inherits** every attribute of `Account`
that it does not define itself. It adds one attribute, `fee`, and it
**overrides** one method, `withdraw`. The rule for attributes only gets
longer by one step.

> **The value of `obj.name`**, complete. Python looks in the instance,
> then in the class of the instance, then in the base class of that class,
> then in *its* base class, and so on. The first value that is found is
> the answer.

- `ch.balance` is found in the instance. The method that put it there is
  `Account.__init__`, found in the base class when `CheckingAccount(100)`
  was called.
- `ch.fee` and `ch.withdraw` are found in `CheckingAccount`.
- `ch.deposit` and `ch.interest` are found in `Account`.

<!-- figure: trace
objects: classes
class: Account
class: CheckingAccount
given: __init__
program:
    ch = CheckingAccount(100)
run: print(ch.deposit(20), ch.withdraw(30))
-->

The body of the new `withdraw` says: do what an account does, with the
amount and the fee. `Account.withdraw` is the plain function of the base
class, so the object has to be passed by hand, as in section 6. Writing
`self.withdraw(amount + self.fee)` here would be a mistake: the lookup
would start at the object again, find `CheckingAccount.withdraw` again,
and never stop. And the fee is `self.fee`, not `CheckingAccount.fee`, so
that one account, or a later subclass, can have a fee of its own.

> **Supporting.** `super().withdraw(amount + self.fee)` does the same as
> `Account.withdraw(self, amount + self.fee)`. Inside a method, `super()`
> stands for "this object, with the lookup starting at the base class".
> It is the usual way to write the call, and the reading uses it.

```python
>>> isinstance(ch, CheckingAccount), isinstance(ch, Account)
(True, True)
>>> isinstance(Account(5), CheckingAccount)
False
```

A checking account *is an* account, and `isinstance` says so. Every
function that works on accounts works on checking accounts as well.

The lookup always starts at the object, and this has a consequence that
makes inheritance more than a way to save typing. Hour 1 left a problem
open: a square that is a rectangle except for its name.

```python
class Rectangle:
    """A rectangle with a width and a height."""
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def name(self):
        return "rectangle"
    def describe(self):
        return f"a {self.name()} of area {self.area()}"

class Square(Rectangle):
    """A rectangle whose sides are equal."""
    def __init__(self, side):
        Rectangle.__init__(self, side, side)
    def name(self):
        return "square"
```

```python
>>> Rectangle(3, 4).describe()
'a rectangle of area 12'
>>> Square(3).describe()
'a square of area 9'
>>> shapes = [Rectangle(3, 4), Square(2), Square(1)]
>>> sum([shape.area() for shape in shapes])
17
```

`describe` is written once, in `Rectangle`. When it runs for a square,
`self` is the square, so `self.name()` finds `Square.name`. A method of
the base class calls a method that the subclass has replaced. The base
class gives the outline, and each subclass fills in what is special about
it.

`Square` also has an `__init__` of its own, with one parameter instead of
two. It hands the work to the `__init__` of the base class, which sets the
two attributes that `area` needs.

A last word of caution. Inheritance says *is a*: a square is a rectangle,
and a checking account is an account. Most relations between objects are
of another kind. A bank *has* accounts, and a queue *has* links: such an
object keeps the others in its attributes, and inherits nothing from
them. When both would work, an attribute is the safer choice.

#### Try it now [Core live] — a savings account (5 minutes)

Write `SavingsAccount`, a subclass of `Account`. Its `withdraw` refuses an
amount above 50 with the string `"Over the limit"`, and otherwise does
what an account does.

```text
>>> s = SavingsAccount(100)
>>> s.withdraw(60)
'Over the limit'
>>> s.withdraw(40)
60
>>> s.deposit(500)
560
```

<details>
<summary>Reveal solution</summary>

```python
class SavingsAccount(Account):
    """An account that pays out at most 50 at a time."""
    limit = 50
    def withdraw(self, amount):
        if amount > self.limit:
            return "Over the limit"
        return Account.withdraw(self, amount)
```

```python
>>> s = SavingsAccount(100)
>>> s.withdraw(60)
'Over the limit'
>>> s.withdraw(40)
60
>>> s.deposit(500)
560
>>> s.withdraw(50), s.withdraw(50)
(510, 460)
```

The class needs no `__init__` and no `deposit`: both are found in
`Account`. The limit is a class attribute, so the whole bank can change it
in one place.

</details>

### 11. Linked lists made of objects

Week 7 built linked lists from pairs: `pair(1, pair(2, pair(3, nil)))`.
Those pairs could not change. A class with two attributes gives us a pair
that can.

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
```

```python
>>> s = Link(1, Link(2, Link(3)))
>>> s
Link(1, Link(2, Link(3)))
>>> s.first
1
>>> s.rest.first
2
>>> s.rest.rest.rest is Link.empty
True
```

A linked list is `Link.empty` or a `Link` object whose `rest` is a linked
list: the definition of Week 7, word for word. `Link.empty` is a class
attribute, one value that stands for the empty list as `nil` did. The
default value of `rest` makes `Link(3)` a list of one item. `s.first` and
`s.rest` are what `first(s)` and `rest(s)` were, and the recursive
functions of Week 7 carry over with new spelling.

```python
def length(s):
    """Return the number of items of the linked list s."""
    if s is Link.empty:
        return 0
    return 1 + length(s.rest)

def to_list(s):
    """Return a Python list of the items of the linked list s."""
    result = []
    while s is not Link.empty:
        result.append(s.first)
        s = s.rest
    return result
```

```python
>>> length(s), to_list(s)
(3, [1, 2, 3])
```

What is new is that a link can change.

```python
>>> s.rest.first = 9
>>> s
Link(1, Link(9, Link(3)))
>>> s.rest = Link(7, s.rest)
>>> s
Link(1, Link(7, Link(9, Link(3))))
```

The second assignment puts a new item into the middle of the list. It
makes one link and changes one attribute, however long the list is.

```text
before:   s → [1 | •]──→[9 | •]──→[3 | ()]

after:    s → [1 | •]   [9 | •]──→[3 | ()]
                   │     ↑
                   └→[7 | •]
```

A Python list keeps its items side by side, so `numbers.insert(1, 7)` has
to move every later item one place (Week 10). In a linked list nothing
moves: only a pointer changes. The price is the one of Week 7: there is
no index, and reaching the middle means walking there.

```python
def double_in_place(s):
    """Replace every item of the linked list s by its double."""
    while s is not Link.empty:
        s.first = 2 * s.first
        s = s.rest

def add_at_end(s, item):
    """Add the item as a new last link of the linked list s, which is not
    empty."""
    while s.rest is not Link.empty:
        s = s.rest
    s.rest = Link(item)
```

```python
>>> double_in_place(s)
>>> s
Link(2, Link(14, Link(18, Link(6))))
>>> add_at_end(s, 5)
>>> s
Link(2, Link(14, Link(18, Link(6, Link(5)))))
```

In both functions the assignment `s = s.rest` binds the local name `s` to
the next link. It changes no link. The assignments to `s.first` and
`s.rest` do change a link, and the caller sees them, because the caller's
name and the local name lead to the same objects. Week 7's `append` had to
build every pair of its first argument anew. `add_at_end` walks to the
last link and changes it.

Everything that Week 10 said about lists with several names holds for
links.

```python
>>> t = s.rest.rest
>>> t
Link(18, Link(6, Link(5)))
>>> t.first = 0
>>> s
Link(2, Link(14, Link(0, Link(6, Link(5)))))
```

`t` is not a copy of the end of `s`. It is the third link of `s`, under a
second name.

<!-- figure: trace
class: Link
given: __init__, __repr__
program:
    s = Link(1, Link(2, Link(3)))
    t = s.rest
    t.first = 9
    s.rest = Link(7, t)
run: print(s)
-->

> **Lisp connection.** SICP section 3.3.1 changes pairs with `set-car!`
> and `set-cdr!`, and then shows that nothing new is needed for them: a
> pair that can change is a procedure with local state, which is told by a
> message what to do.
>
> ```scheme
> (define (cons x y)
>   (define (set-x! v) (set! x v))
>   (define (set-y! v) (set! y v))
>   (define (dispatch m)
>     (cond ((eq? m 'car) x)
>           ((eq? m 'cdr) y)
>           ((eq? m 'set-car!) set-x!)
>           ((eq? m 'set-cdr!) set-y!)
>           (else (error "Undefined operation -- CONS" m))))
>   dispatch)
> ```
>
> The book's heading for this is "Mutation is just assignment". Our `Link`
> is the same object in Python's notation: `x` and `y` are the attributes
> `first` and `rest`, and the four messages are the two dot expressions
> and the two assignments to them.

### 12. A queue

People wait in a **queue**: whoever came first is served first. A program
that handles requests in the order of their arrival needs the same thing:
a collection that takes new items at one end, the rear, and gives them
back at the other end, the front.

A Python list can do it, with `append` and `pop(0)`. But `pop(0)` moves
every other item one place to the front. A linked list gives the front
item in one step, and with one more pointer it reaches its last link in
one step too.

```python
class Queue:
    """A queue: items leave in the order in which they came."""
    def __init__(self):
        self.front = Link.empty
        self.rear = Link.empty
    def is_empty(self):
        return self.front is Link.empty
    def enqueue(self, item):
        """Add the item at the rear."""
        link = Link(item)
        if self.is_empty():
            self.front = link
        else:
            self.rear.rest = link
        self.rear = link
    def dequeue(self):
        """Remove the item at the front and return it."""
        item = self.front.first
        self.front = self.front.rest
        return item
```

```python
>>> q = Queue()
>>> q.enqueue("a")
>>> q.enqueue("b")
>>> q.enqueue("c")
>>> q.front
Link('a', Link('b', Link('c')))
>>> q.rear
Link('c')
>>> q.dequeue()
'a'
>>> q.dequeue()
'b'
>>> q.front
Link('c')
>>> q.enqueue("d")
>>> q.dequeue(), q.dequeue(), q.is_empty()
('c', 'd', True)
```

The queue object has two attributes, and both lead into one chain of
links.

```text
          q.front                 q.rear
             ↓                       ↓
          ['a' | •]──→['b' | •]──→['c' | ()]
```

`enqueue` makes a new link, hangs it on the link that `rear` names, and
moves `rear` to it. `dequeue` reads the first item and moves `front` to
the next link. Neither walks along the list, so both take the same small
number of steps for a queue of three items and for a queue of a million.

The two pointers must be kept in step, and the empty queue is the place
where this needs thought. `enqueue` asks `is_empty()` first: with no link
to hang the new one on, the new link becomes the front as well. `dequeue`
does not touch `rear`. After the last item has left, `rear` still names
the link that held it, and that does no harm, because `enqueue` looks at
`front` to decide whether the queue is empty.

<!-- figure: trace
objects: yes
setup:
    class Link:
        empty = ()
        def __init__(self, first, rest=empty):
            self.first = first
            self.rest = rest
class: Queue
given: Link.__init__, is_empty
program:
    q = Queue()
    q.enqueue("a")
    q.enqueue("b")
    q.enqueue("c")
run: print(q.dequeue(), q.dequeue())
-->

The queue *has* links, and it is not a link: its two attributes name
links, and nobody outside needs to know that. A program that uses `Queue`
calls `enqueue`, `dequeue`, and `is_empty`, and the class is free to keep
its items in another way tomorrow.

#### Try it now [Core live] — how long is the queue? (7 minutes)

Give the class `Queue` a method `size()` that returns the number of items
in the queue. It must not walk along the links: a queue of a million items
should answer as fast as a queue of three. Which methods have to change?

<details>
<summary>Reveal solution</summary>

```python
class Queue:
    """A queue: items leave in the order in which they came."""
    def __init__(self):
        self.front = Link.empty
        self.rear = Link.empty
        self.count = 0
    def is_empty(self):
        return self.front is Link.empty
    def size(self):
        return self.count
    def enqueue(self, item):
        """Add the item at the rear."""
        link = Link(item)
        if self.is_empty():
            self.front = link
        else:
            self.rear.rest = link
        self.rear = link
        self.count = self.count + 1
    def dequeue(self):
        """Remove the item at the front and return it."""
        item = self.front.first
        self.front = self.front.rest
        self.count = self.count - 1
        return item
```

```python
>>> q = Queue()
>>> q.enqueue("a")
>>> q.enqueue("b")
>>> q.size()
2
>>> q.dequeue()
'a'
>>> q.size()
1
```

The queue keeps a third piece of state, and every method that changes the
number of items keeps it right: `__init__`, `enqueue`, and `dequeue`. This
is the bargain of Week 10 again. Remembering an answer saves the work of
computing it, and costs the care of keeping it true.

</details>

> **Lisp connection.** The queue of SICP section 3.3.2 is a pair of two
> pointers, `front-ptr` and `rear-ptr`, into a list:
>
> ```scheme
> (define (insert-queue! queue item)
>   (let ((new-pair (cons item '())))
>     (cond ((empty-queue? queue)
>            (set-front-ptr! queue new-pair)
>            (set-rear-ptr! queue new-pair)
>            queue)
>           (else
>            (set-cdr! (rear-ptr queue) new-pair)
>            (set-rear-ptr! queue new-pair)
>            queue))))
> ```
>
> This is our `enqueue`, case for case, and `empty-queue?` looks at the
> front pointer alone, as `is_empty` does. Exercise 3.22 asks for the same
> queue as a procedure with local state, in the style of Hour 1, and
> Exercise 3.23 for a queue that can add and remove at both ends.

### 13. Trees made of objects

The trees of Week 8 become objects in the same way: a label, and a list of
branches that are trees.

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
```

```python
>>> t = Tree(1, [Tree(2, [Tree(4)]), Tree(3)])
>>> t.label, t.branches[0].label, t.branches[1].is_leaf()
(1, 2, True)
```

`label(t)` and `branches(t)` of Week 8 are now `t.label` and `t.branches`,
and `is_leaf` is a method. `__init__` copies the branches into a new list,
so that every tree has a list of its own (the default value is an empty
tuple, which cannot be shared by mistake). A tree recursion looks as it
did in Week 8. A function that changes the tree is new.

```python
def total(t):
    """Return the sum of all labels of the tree t."""
    return t.label + sum([total(b) for b in t.branches])

def double_tree(t):
    """Replace every label of the tree t by its double."""
    t.label = 2 * t.label
    for b in t.branches:
        double_tree(b)
```

```python
>>> total(t)
10
>>> double_tree(t)
>>> t
Tree(2, [Tree(4, [Tree(8)]), Tree(6)])
>>> t.branches[1].branches.append(Tree(10))
>>> t
Tree(2, [Tree(4, [Tree(8)]), Tree(6, [Tree(10)])])
```

`double_tree` returns nothing. It walks through the tree that it was
given and changes each label where it stands. The last assignment lets a
leaf grow a branch: the list of branches is a Python list, with everything
that Week 10 said about lists.

<!-- figure: trace
class: Tree
function: double_tree
given: __init__, __repr__, is_leaf
program:
    t = Tree(1, [Tree(2, [Tree(4)]), Tree(3)])
    double_tree(t)
run: print(t)
-->

### 14. Closures and objects

This lecture built the same account four times. Two of the forms are worth
putting side by side: the function with local state of Hour 1, and the
instance of a class.

| | A function with local state | An instance of a class |
|---|---|---|
| The state is kept in | the frame of `make_account` | the attributes of the instance |
| A new object is made by | a call of `make_account` | a call of the class |
| An operation is | an inner function | a method |
| It reaches the state through | the names of the parent frame | `self` |
| It changes the state with | `nonlocal` and assignment | assignment to `self.name` |
| An operation is chosen by | a message: `acc("withdraw")` | a dot expression: `acc.withdraw` |
| What all objects share is in | the body of `make_account` | the class |

Every line says the same thing twice. A frame with names in it and an
instance with attributes in it are the same idea, and so are a function
that was created in that frame and a method that receives the instance.
An old saying among programmers goes: objects are a poor man's closures.
A second one answers: closures are a poor man's objects. Both are right.

Which form should a program use? A function with local state is the
lighter tool. It is the natural choice where one operation needs a little
memory: a counter, an accumulator, `memo` of Week 10. A class is the
better choice as soon as there are several operations, several kinds of
object that should answer the same messages, or values that should be
displayed, compared, and added. In Python that is most of the time, and
the rest of this course uses classes for its data types.

You can now also read the file that you have imported since Week 6. Open
`sicp.py`: `pair` creates an instance of a class with two attributes and a
`__repr__`, and `first` and `rest` read them. The attributes are named
`_first` and `_rest`, with the underscore that says "keep out", and the
module offers no way to assign to them. That is all there was to the pairs
that could not change.

> **Supporting.** An object can be made to look like a function. A class
> with a method `__call__` has instances that can be called:
>
> ```python
> >>> class Counter:
> ...     def __init__(self):
> ...         self.count = 0
> ...     def __call__(self):
> ...         self.count = self.count + 1
> ...         return self.count
> >>> tick = Counter()
> >>> tick(), tick(), tick.count
> (1, 2, 2)
> ```
>
> `tick()` is `tick.__call__()`. This is `make_counter` of Week 10 as a
> class, with one difference: the count can be read from outside.

> **Supporting.** The reading, *Composing Programs*, writes its small
> classes with a line `@dataclass` above the class statement:
>
> ```python
> >>> from dataclasses import dataclass
> >>> @dataclass
> ... class Position:
> ...     lat: float
> ...     lon: float
> >>> here = Position(24.8, 121.0)
> >>> here
> Position(lat=24.8, lon=121.0)
> >>> here == Position(24.8, 121.0)
> True
> ```
>
> The body lists the attributes, each with the type that it is meant to
> hold, and `@dataclass` writes `__init__`, `__repr__`, and `__eq__` from
> that list. A data class is a class in every other way, and it can have
> methods. This course writes the three methods out, so that nothing
> happens behind the scene.

---

## Summary

- An **object** is state together with the operations on it. In SICP it
  is a function with local state that answers **messages**:
  `acc("withdraw")(30)`. A dictionary of functions is the same object
  with a table in place of the chain of `if` statements.
- A **table of operations** holds a function for every pair of an
  operation and a kind of data. The data carry a **tag**, and
  `apply_generic` looks the function up. This is **data-directed
  programming**: a new kind of data and a new operation are new entries,
  and nothing that exists changes. A function with cases is one column
  of the table, an object that dispatches is one row, and a class is a
  row that Python keeps.
- A **class** describes a kind of object. Calling the class creates an
  **instance** and calls `__init__` with it. A **method** is a function
  of the class, and `obj.method(x)` calls it with `obj` as its first
  argument, `self`.
- `obj.name` is looked up in the instance, then in its class, then in the
  base classes. `obj.name = value` binds in the instance. A class
  attribute is one value for all instances.
- **Special methods** connect a class to the notation of the language:
  `__repr__` and `__str__` to the display, `__eq__` to `==`, `__add__` to
  `+`. Numbers, strings, and lists are objects of the same kind.
- A **subclass** inherits everything that it does not override. The
  lookup starts at the object every time, so a method of the base class
  can call a method that the subclass has replaced. Inherit where one
  thing *is* another, and keep an attribute where it *has* another.
- `Link` and `Tree` are the linked lists and trees of Weeks 7 and 8 as
  objects that can change. A new link is put into a list by changing one
  attribute, and a `Queue` with a pointer to each end adds and removes in
  a fixed number of steps.
- A frame with a function that was created in it and an instance with
  its methods are two forms of one idea.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
def make_light():
    on = False
    def dispatch(message):
        nonlocal on
        if message == "press":
            on = not on
        return "on" if on else "off"
    return dispatch

lamp, torch = make_light(), make_light()
seen = [lamp("press"), lamp("look"), torch("look"), lamp("press")]
print(seen)
```

**2.**

```python
TABLE = {}

def put(operation, tag, function):
    TABLE[(operation, tag)] = function

def apply_generic(operation, datum):
    return TABLE[(operation, datum[0])](datum[1])

put("size", "word", lambda text: len(text))
put("size", "pair", lambda parts: 2)
put("double", "word", lambda text: ("word", text + text))
put("size", "pair", lambda parts: len(parts[0]) + len(parts[1]))

doubled = apply_generic("double", ("word", "ab"))
things = [("word", "abc"), ("pair", ("ab", "c")), doubled]
sizes = [apply_generic("size", thing) for thing in things]
print(sizes, len(TABLE))
```

**3.**

```python
class Jar:
    def __init__(self, sweets):
        self.sweets = sweets
    def take(self, n):
        self.sweets = self.sweets - n
        return n

red = Jar(10)
blue = Jar(10)
green = red
taken = red.take(3) + green.take(2)
print(taken, red.sweets, blue.sweets, red is green)
```

**4.**

```python
class Cat:
    lives = 9
    def __init__(self, name):
        self.name = name

tom = Cat("Tom")
kit = Cat("Kit")
tom.lives = 8
Cat.lives = 7
print(tom.lives, kit.lives, Cat.lives)
```

**5.**

```python
class Shelf:
    books = []
    def add(self, title):
        self.books.append(title)

top = Shelf()
low = Shelf()
top.add("SICP")
low.books = low.books + ["HtDP"]
top.add("CP")
print(top.books, low.books)
```

**6.**

```python
class Money:
    def __init__(self, cents):
        self.cents = cents
    def __repr__(self):
        return f"Money({self.cents})"
    def __add__(self, other):
        return Money(self.cents + other.cents)
    def __eq__(self, other):
        return self.cents == other.cents

coins = [Money(5), Money(10)]
purse = coins[0] + coins[1]
print(coins, purse, purse == Money(15), purse is Money(15))
```

**7.**

```python
class Animal:
    def sound(self):
        return "..."
    def speak(self):
        return self.sound() + "!"

class Duck(Animal):
    def sound(self):
        return "Quack"

class Robot(Duck):
    def speak(self):
        return "Beep. " + Duck.speak(self)

calls = [Animal().speak(), Duck().speak(), Robot().speak()]
print(calls, isinstance(Robot(), Animal))
```

**8.**

```python
class Link:
    empty = ()
    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest

chain = Link(1, Link(2, Link(3)))
tail = chain.rest
tail.first = 20
chain.rest = Link(10, tail)
tail = tail.rest
values = [chain.first, chain.rest.first, chain.rest.rest.first, tail.first]
print(values)
```

**9.**

```python
class Wallet:
    def __init__(self):
        self.notes = []
    def put(self, note):
        self.notes.append(note)
        return self

mine = Wallet()
yours = Wallet().put(5)
same = mine.put(10).put(20)
yours.notes = mine.notes
mine.notes.append(50)
print(mine.notes, yours.notes, same is mine, mine is yours)
```

<details>
<summary>Reveal answers</summary>

The last line of each item displays the following.

```python
>>> print(seen)
['on', 'on', 'off', 'off']
>>> print(sizes, len(TABLE))
[3, 3, 4] 3
>>> print(taken, red.sweets, blue.sweets, red is green)
5 5 10 True
>>> print(tom.lives, kit.lives, Cat.lives)
8 7 7
>>> print(top.books, low.books)
['SICP', 'CP'] ['SICP', 'HtDP']
>>> print(coins, purse, purse == Money(15), purse is Money(15))
[Money(5), Money(10)] Money(15) True False
>>> print(calls, isinstance(Robot(), Animal))
['...!', 'Quack!', 'Beep. Quack!'] True
>>> print(values)
[1, 10, 20, 3]
>>> print(mine.notes, yours.notes, same is mine, mine is yours)
[10, 20, 50] [10, 20, 50] True False
```

- Item 1: each call of `make_light` has a frame with an `on` of its own.
  The lamp is pressed twice, and the torch is only looked at.
- Item 2: the table has three entries, because the second `put` for the
  size of a pair replaced the first. A pair now has the size of its two
  parts together, 3. `"double"` returns tagged data again, the word
  `"abab"`, and `"size"` finds its function by that tag.
- Item 3: `green` is a second name for the jar `red`, so both calls take
  from one jar. `blue` is another jar, which started equal.
- Item 4: `tom.lives = 8` gives the instance `tom` an attribute of its
  own. The later change of the class attribute shows through `kit`, which
  has none.
- Item 5: `append` changes the one list of the class, which every shelf
  without a list of its own finds. The assignment `low.books = ...` gives
  `low` a new list, made by `+` from the list of the class at that moment;
  the later `"CP"` goes to the list of the class.
- Item 6: the list is displayed with the `__repr__` of its items. `+`
  calls `__add__`, which makes a new object, and `==` calls `__eq__`. The
  two objects with 15 cents are equal and are not one object.
- Item 7: `speak` is found in `Animal` for a duck, and the `self.sound()`
  in it finds `Duck.sound`, because the lookup starts at the object. For
  a robot, `Robot.speak` runs first and then calls `speak` of the base
  classes by name; `sound` is found in `Duck`.
- Item 8: `tail` names the second link, and its item becomes 20. The new
  link with 10 is put in front of it. Then the name `tail` moves on to the
  last link, which changes no link at all.
- Item 9: `put` returns the wallet itself, so calls can follow each other,
  and `same` is one more name for the wallet `mine`. After
  `yours.notes = mine.notes` the two wallets share one list, and the 50
  shows in both. The wallets are still two objects.

</details>

---

## Looking ahead

Exam 8 takes place next week. It covers Weeks 10 and 11: state and
mutation, and objects.

The `for` statement has walked over lists, tuples, strings, ranges, and
dictionaries since Week 7. How can one statement work with so many kinds
of data? The answer is message passing. `for` asks its object for an
**iterator**, and then sends that iterator one message again and again:
give me the next item. Any object that answers these two messages can
stand in a `for` statement, and with the statement `yield` a function can
become such an object. **Iterators and generators** are the subject of
Week 12.
