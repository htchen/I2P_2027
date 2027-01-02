# Week 15 Lecture Notes — Interpretation of Programs II

> Part V · Programs as Data · Reading: *Composing Programs*, second
> edition, 3.5; *SICP* 4.1.1–4.1.4

---

## Student route

- **Core:** represent an environment as a chain of frames; evaluate a
  name and a combination in an environment; say what a special form is,
  and give the rules of `define`, `if`, `lambda`, and `quote`; represent
  a function as parameters, a body, and an environment; apply a function
  by evaluating its body in a new frame; write small programs in the
  language of the interpreter; tell lexical scope from dynamic scope.
- **Practice:** work through the [Week 15 practice problems](../practice/README.md).
  Their four levels are those of an examination: problems 1–5 are
  Fundamental, like its Problem 1; problems 6–10 are Standard, like
  Problem 2; problems 11–14 are Intermediate, like Problem 3; and
  problems 15–16 are Challenging, like Problem 4. The minimum is
  problems 1–10. But Problems 3 and 4 of an examination carry 6 of its 10
  points, so go on to problems 11–16 when you can. Problems 17 and 18 do not
  ask for a function from a specification. In problem 17 you write the tests
  that tell a right interpreter from wrong ones (Intermediate). In
  problem 18 you read a program in the small Lisp that does not say what it
  computes, and you write it again in Python (Intermediate). The
  [examples](../examples/) are complete programs that you can run and
  change.
- **Review:** solve two earlier problems again, without looking at your old
  solutions: [A Gradebook](../../week11/practice/README.md#p04-a-gradebook)
  (Week 11, problem 4: a class whose objects keep a dictionary) and
  [The First Answer](../../week13/practice/README.md#p01-the-first-answer)
  (Week 13, problem 1: calling functions without parameters, and no more of
  them than needed). On the website, **Start over** gives the empty starter
  back.
- **Supporting ideas:** the checks inside the primitive functions,
  `begin`, `eval` as a function of the language, and the limit of the
  recursion are good to have seen. The idea behind them matters more: the
  environment diagrams that you have drawn since Week 5 describe a
  program, and this week we write that program.
- **Lisp connection:** boxes marked *Lisp connection* show the evaluator
  of SICP section 4.1, which is written in the language that it
  evaluates. The boxes are not examined.

**Examinations.** There is no examination this week. Exam 10, in Week 16,
covers Weeks 14 and 15: the calculator, exceptions, and the interpreter
of this lecture.

---

## Learning objectives

By the end of this lecture, you should be able to:

1. Represent an environment as a chain of frames, and bind and look up
   names in it.
2. Evaluate a name and a combination in an environment, and explain why
   the operator of a combination is evaluated as well.
3. Say what makes an expression a special form, and give the evaluation
   rules of `define` and `if`.
4. Represent a function as its parameters, its body, and its environment,
   and apply it by evaluating the body in a new frame.
5. Follow the cycle of `lisp_eval` and `lisp_apply` for a recursive
   function and for a function that returns a function.
6. Use `quote` and lists to treat expressions as data, and write programs
   in the small Lisp.
7. Tell lexical scope from dynamic scope, name the line of the
   interpreter that decides between them, and say what the interpreter
   shows about Python.

---

## Three-hour plan

| Hour | Main question | In-class production |
|------|---------------|---------------------|
| 1 | Where does a name get its value? | Build frames, evaluate expressions in an environment, and add `define` and `if` |
| 2 | What is a function, and what happens in a call? | Add `lambda`, apply functions, and follow recursive calls and closures through their frames |
| 3 | What can the language do, and which of its rules did we choose? | Use `quote` and lists, write programs in the small Lisp, and compare two rules of scope |

As before, each hour has short **Try it now** exercises. Predict on paper
first, then run the code. Open **Reveal solution** only after an attempt.

---

## Hour 1 — Names

### 1. From a calculator to a language

Last week's calculator evaluates, and it cannot abstract. It has no
names, so nothing can be kept from one line to the next. It has no
functions of its user, so every computation must be typed out in full.
At the end of this lecture a session will look like this:

```text
lisp> (define radius 5)
radius
lisp> (* 3.14 (* radius radius))
78.5
lisp> (define (square x) (* x x))
square
lisp> (square (+ radius 1))
36
lisp> (define (fact n) (if (= n 0) 1 (* n (fact (- n 1)))))
fact
lisp> (fact 20)
2432902008176640000
lisp> (define (make-adder n) (lambda (k) (+ n k)))
make-adder
lisp> ((make-adder 3) 4)
7
```

This is a programming language. It has names, functions, recursion, and
functions that return functions: most of Weeks 1 to 5 of this course can
be written in it. It is a small dialect of Lisp, close to the Scheme of
the *Lisp connection* boxes, and we call it **the small Lisp**.

Three things are new.

- **Names.** `(define radius 5)` must be remembered, and `radius` must
  be found again. The interpreter needs a memory: an environment.
- **Functions of the user.** `(lambda (k) (+ n k))` makes a function, and
  the interpreter must be able to apply it. Last week it could only
  apply the operators that we had written in Python.
- **Special forms.** `define`, `if`, and `lambda` do not follow the rule
  "evaluate the operands, then apply the operator". Each has a rule of
  its own.

One thing stays as it was: the reader. The notation has not changed. A
definition, a choice, and a function are written with atoms and
parentheses, as a sum is, and last week's reader turns every such text
into nested tuples.

```python
class LispError(Exception):
    """A mistake in a program of the small Lisp."""

def tokenize(text):
    """Return the list of the tokens of the string text."""
    spaced = text.replace("(", " ( ").replace(")", " ) ")
    return spaced.split()

def atom(token):
    """Return the number that token shows, or token itself if it shows none."""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token

def read_from(tokens):
    """Take the tokens of one expression from the front of the list, and return it."""
    if len(tokens) == 0:
        raise LispError("unexpected end of input")
    token = tokens.pop(0)
    if token == "(":
        parts = []
        while tokens[:1] != [")"]:
            parts.append(read_from(tokens))
        tokens.pop(0)
        return tuple(parts)
    if token == ")":
        raise LispError("unexpected )")
    return atom(token)

def read(text):
    """Return the expression that the string text shows."""
    tokens = tokenize(text)
    expression = read_from(tokens)
    if len(tokens) > 0:
        raise LispError("unexpected " + tokens[0])
    return expression
```

This is last week's code, word for word. Only the class of its
exceptions has a new name, because the language is no calculator any
more.

```python
>>> read("(define (square x) (* x x))")
('define', ('square', 'x'), ('*', 'x', 'x'))
>>> read("(if (= n 0) 1 (* n (fact (- n 1))))")
('if', ('=', 'n', 0), 1, ('*', 'n', ('fact', ('-', 'n', 1))))
```

To the reader a definition is a tuple of three parts, and `define` is a
symbol like `square`. What the tuple *means* is the business of the
evaluator, and the evaluator is the subject of this lecture. We also
keep three small functions for expressions:

```python
def is_symbol(x):
    """Return True if x is a symbol."""
    return isinstance(x, str)

def operator(e):
    """Return the operator of the combination e."""
    return e[0]

def operands(e):
    """Return the tuple of the operands of the combination e."""
    return e[1:]
```

### 2. Frames

Where does a name get its value? We have answered this question with
pictures since Week 1. Here is one of them, for a program that defines
`x` and `square` and is in the middle of the call `square(4)`:

```text
Global frame
    x       →  3
    square  →  function square(x)  [parent=Global]

f1: square(4)  [parent=Global]
    x  →  4
```

A **frame** holds bindings of names to values, and every frame but the
global one has a parent. The third part of the environment rule of
Week 5 says how a name is found: look in the current frame; if the name
is not bound there, look in the parent of that frame, then in the parent
of the parent, and so on, up to the global frame.

A picture cannot run a program. But everything in this picture is data
that we know how to build: a set of bindings is a dictionary (Week 10),
and a thing that has bindings and a parent is an object (Week 11).

```python
class Frame:
    """A frame of an environment: bindings of names to values, and a parent frame."""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins at this frame."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)

    def __repr__(self):
        if self.parent is None:
            return "<global frame>"
        items = self.bindings.items()
        pairs = [f"{name}={value}" for name, value in items]
        return "<frame " + ", ".join(pairs) + ">"
```

The global frame is the frame whose parent is `None`. Here are the two
frames of the picture.

```python
>>> g = Frame(None)
>>> g.define("x", 3)
>>> g.define("y", 10)
>>> f1 = Frame(g)
>>> f1.define("x", 4)
>>> f1
<frame x=4>
>>> f1.parent
<global frame>
>>> f1.lookup("x"), f1.lookup("y"), g.lookup("x")
(4, 10, 3)
>>> f1.lookup("z")
Traceback (most recent call last):
  ...
LispError: unknown name: z
```

`lookup` is the rule of Week 5, line by line.

- `f1.lookup("x")` finds `x` in `f1` itself. The binding in the global
  frame is not looked at: the inner `x` hides the outer one.
- `f1.lookup("y")` does not find `y` in `f1`, so it asks the parent, and
  the parent finds it.
- `g.lookup("x")` is 3. `f1.define("x", 4)` made a binding in `f1` and
  changed nothing in `g`. `define` always works on one frame, the frame
  that it is called on.
- `f1.lookup("z")` asks `f1`, then `g`, and `g` has no parent to ask.

The method calls itself on the parent. A frame and its parent are linked
as the items of a linked list were in Week 7, and `lookup` walks along
the links as the recursive functions on linked lists did there.

The chain of frames from a frame up to the global frame is called an
**environment** (Week 5). We need no class for it. The first frame of
the chain stands for the whole chain, because the other frames are
reached from it through `parent`. From now on "the environment `env`" is
a `Frame`.

Two frames can have the same parent. Then the frames form a tree, and
every frame sees its own bindings and those of the frames above it, and
none of its neighbours.

```python
>>> f2 = Frame(g)
>>> f2.define("x", 5)
>>> f1.lookup("x"), f2.lookup("x"), f2.lookup("y")
(4, 5, 10)
```

That is what two calls of one function look like: each call has a frame
of its own with its own `x`, and both frames have the same parent.

<!-- figure: trace
objects: yes
class: LispError
class: Frame
given: Frame.__init__, Frame.define, Frame.__repr__
program:
    g = Frame(None)
    g.define("x", 3)
    g.define("y", 10)
    f1 = Frame(g)
    f1.define("x", 4)
    f2 = Frame(g)
    f2.define("x", 5)
run: print(f1.lookup("x"), f1.lookup("y"), f2.lookup("x"))
error: print(f2.lookup("z"))
start: 3
-->

The picture **Objects** of the figure shows the three frames as the
objects that they are: each has its dictionary of bindings, and the
`parent` of `f1` and of `f2` leads to the global frame. It is the
environment diagram of Week 5, drawn from the data of a program.

#### Try it now [Core live] — three frames and a fourth (4 minutes)

Predict the value of each numbered line, or the error.

```text
g = Frame(None)
g.define("a", 1)
g.define("b", 2)
f1 = Frame(g)
f1.define("b", 20)
f2 = Frame(f1)
f2.define("c", 300)
f3 = Frame(g)
f3.define("a", 1000)

1.  f2.lookup("a") + f2.lookup("b") + f2.lookup("c")
2.  f3.lookup("a") + f3.lookup("b")
3.  f3.lookup("c")
```

Then `f1.define("a", 10)` is executed. What are `f2.lookup("a")`,
`f3.lookup("a")`, and `g.lookup("a")` now?

<details>
<summary>Reveal solution</summary>

```python
>>> g = Frame(None)
>>> g.define("a", 1)
>>> g.define("b", 2)
>>> f1 = Frame(g)
>>> f1.define("b", 20)
>>> f2 = Frame(f1)
>>> f2.define("c", 300)
>>> f3 = Frame(g)
>>> f3.define("a", 1000)
>>> f2.lookup("a") + f2.lookup("b") + f2.lookup("c")
321
>>> f3.lookup("a") + f3.lookup("b")
1002
>>> f3.lookup("c")
Traceback (most recent call last):
  ...
LispError: unknown name: c
>>> f1.define("a", 10)
>>> f2.lookup("a"), f3.lookup("a"), g.lookup("a")
(10, 1000, 1)
```

The environment of `f2` is the chain `f2`, `f1`, `g`: it finds `c` in
the first frame, `b` in the second, and `a` in the third. The
environment of `f3` is `f3`, `g`. The frame `f2` is not in it, so `c` is
unknown there, although the frame that binds `c` exists.

After `f1.define("a", 10)` the chain of `f2` meets an `a` one frame
earlier than before. Nothing has changed for `f3` and for `g`, which do
not have `f1` in their chains.

</details>

### 3. Evaluating in an environment

Last week `calc_eval(e)` had one parameter, and it had no use for a
symbol: `x has no value`. Now the evaluator gets a second parameter, the
environment in which the expression is evaluated, and the meaning of the
language becomes this:

- The value of a number is the number.
- The value of a symbol is the value that the environment binds it to.
- To evaluate a combination, evaluate its operator and its operands, and
  apply the value of the operator to the values of the operands.

The third rule has changed in one place: the *operator* is evaluated as
well. In `(+ x 1)` the operator is the symbol `+`. Its value is a
function, and the environment holds it, next to the value of `x`. Last
week's table of operators has moved into the environment. `+` is a name
like every other name.

```python
def is_number(x):
    """Return True if x is a number of the small Lisp."""
    return isinstance(x, (int, float)) and not isinstance(x, bool)

def to_lisp(value):
    """Return the value or the expression as a string in the notation of Lisp."""
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, tuple):
        return "(" + " ".join([to_lisp(part) for part in value]) + ")"
    if callable(value):
        return "<primitive>"
    return str(value)

def lisp_eval(e, env):
    """Return the value of the expression e in the environment env."""
    if is_number(e):
        return e
    if is_symbol(e):
        return env.lookup(e)
    if len(e) == 0:
        raise LispError("() has no operator")
    function = lisp_eval(operator(e), env)
    arguments = [lisp_eval(operand, env) for operand in operands(e)]
    return lisp_apply(function, arguments)

def lisp_apply(function, arguments):
    """Apply the function to the list of arguments, and return the result."""
    if callable(function):
        return function(arguments)
    raise LispError("not a function: " + to_lisp(function))
```

`callable(x)` is true if `x` is something that Python can call, such as
a function. In Week 5 we met the message `'int' object is not callable`,
and `callable` is the test behind it. For the moment the only functions
are functions of Python that take the list of the arguments, as the
entries of last week's table did. `sum` is one of them:

```python
>>> env = Frame(None)
>>> env.define("+", sum)
>>> env.define("x", 3)
>>> lisp_eval(read("(+ x 1)"), env)
4
>>> lisp_eval(read("(+ x (+ x x) 100)"), env)
109
>>> lisp_eval(read("x"), env), lisp_eval(read("+"), env) is sum
(3, True)
>>> lisp_eval(read("(+ x y)"), env)
Traceback (most recent call last):
  ...
LispError: unknown name: y
>>> lisp_eval(read("(x 1)"), env)
Traceback (most recent call last):
  ...
LispError: not a function: 3
```

Follow `(+ x 1)`. `lisp_eval` evaluates the operator, the symbol `+`,
and the environment gives the function `sum`. It evaluates the operands:
the environment gives 3 for `x`, and 1 is a number. Then `lisp_apply`
calls `sum([3, 1])`. In the last line the operator is `x`. It is
evaluated like every operator, its value is 3, and 3 cannot be applied.

**The global frame.** A function of the language that is written in
Python is called a **primitive** function. The four of last week come
back unchanged, and as last week, they must speak the language of the
interpreter in their errors too. Two functions that take a function and
return a function (Week 5) add the checks:

```python
def product(numbers):
    """Return the product of a list of numbers."""
    result = 1
    for x in numbers:
        result = result * x
    return result

def subtract(numbers):
    """Return the first number minus the others, or the negative of the only one."""
    if len(numbers) == 0:
        raise LispError("- needs at least one argument")
    if len(numbers) == 1:
        return -numbers[0]
    return numbers[0] - sum(numbers[1:])

def divide(numbers):
    """Return the first number divided by the others, or 1 divided by the only one."""
    if len(numbers) == 0:
        raise LispError("/ needs at least one argument")
    if len(numbers) == 1:
        return 1 / numbers[0]
    return numbers[0] / product(numbers[1:])

def numeric(function):
    """Return a primitive that calls function, and that accepts numbers only."""
    def primitive(arguments):
        for x in arguments:
            if not is_number(x):
                raise LispError("not a number: " + to_lisp(x))
        return function(arguments)
    return primitive

def check_count(needed, given):
    """Raise a LispError unless the two numbers of arguments are equal."""
    if needed != given:
        raise LispError(f"wrong number of arguments: {needed} needed, {given} given")

def exactly(count, function):
    """Return a primitive that calls function with exactly count arguments."""
    def primitive(arguments):
        check_count(count, len(arguments))
        return function(*arguments)
    return primitive
```

`numeric(sum)` is `sum` with a check in front of it. `exactly(2, f)`
turns a function of two parameters into a primitive: it checks that the
list has two items and passes them on with `*` (Week 9). Now the names
that every program starts with fit into one table:

```python
BUILT_IN = {
    "true": True,
    "false": False,
    "+": numeric(sum),
    "-": numeric(subtract),
    "*": numeric(product),
    "/": numeric(divide),
    "=": numeric(exactly(2, lambda a, b: a == b)),
    "<": numeric(exactly(2, lambda a, b: a < b)),
    ">": numeric(exactly(2, lambda a, b: a > b)),
    "not": exactly(1, lambda x: x is False),
}

def global_frame():
    """Return a new global frame that binds the names of the table BUILT_IN."""
    frame = Frame(None)
    for name in BUILT_IN:
        frame.define(name, BUILT_IN[name])
    return frame
```

Every call of `global_frame` returns a new frame, so that every session
and every test starts with a clean memory.

```python
>>> env = global_frame()
>>> env.define("x", 3)
>>> lisp_eval(read("(* (+ x 1) (- x 1))"), env)
8
>>> lisp_eval(read("(< x 5)"), env)
True
>>> to_lisp(lisp_eval(read("(< x 5)"), env))
'true'
>>> to_lisp(lisp_eval(read("+"), env))
'<primitive>'
>>> lisp_eval(read("(+ x true)"), env)
Traceback (most recent call last):
  ...
LispError: not a number: true
>>> lisp_eval(read("(< 1 2 3)"), env)
Traceback (most recent call last):
  ...
LispError: wrong number of arguments: 2 needed, 3 given
```

The comparisons return Python's `True` and `False`, and those are the
truth values of the small Lisp. The names `true` and `false` are bound
to them in the global frame: they are ordinary names, and the reader
knows nothing about them. `to_lisp` writes a value as the language
writes it, so `True` becomes `true`.

One line needs care. For Python `True` is an integer: `True + 1` is 2
(Week 9). The small Lisp does not want that, so `is_number` says that a
truth value is no number, and `(+ x true)` is an error. This is the
first place where we see the language *underneath* an interpreter show
through, and where the interpreter has to decide whether it lets that
happen. Section 13 comes back to it.

#### Try it now [Core live] — be the evaluator (4 minutes)

The environment is `global_frame()` with two more bindings: `x` is 3 and
`y` is 4. Give the value of each expression, as `to_lisp` writes it, or
the error.

```text
1.  (+ x y)
2.  (* x (- y))
3.  (< x y)
4.  ((+ x y))
5.  (+ x (< x y))
6.  (z)
7.  (define z 5)
```

<details>
<summary>Reveal solution</summary>

```python
>>> env = global_frame()
>>> env.define("x", 3)
>>> env.define("y", 4)
>>> texts = ["(+ x y)", "(* x (- y))", "(< x y)"]
>>> [to_lisp(lisp_eval(read(text), env)) for text in texts]
['7', '-12', 'true']
>>> lisp_eval(read("((+ x y))"), env)
Traceback (most recent call last):
  ...
LispError: not a function: 7
>>> lisp_eval(read("(+ x (< x y))"), env)
Traceback (most recent call last):
  ...
LispError: not a number: true
>>> lisp_eval(read("(z)"), env)
Traceback (most recent call last):
  ...
LispError: unknown name: z
>>> lisp_eval(read("(define z 5)"), env)
Traceback (most recent call last):
  ...
LispError: unknown name: define
```

In item 4 the operator is the combination `(+ x y)`. Its value is 7, and
7 is applied to no arguments. In item 6 the operator is evaluated first,
and `z` is unknown.

Item 7 is the surprise. The evaluator treats `(define z 5)` as it treats
every combination. It evaluates the operator, the symbol `define`, and
the global frame has no such name. The next section is about what it
would take to make this line work.

</details>

### 4. `define`: the first special form

Could `define` be one more name in the global frame, bound to a
primitive function? It could not, for two reasons.

- The operands of a combination are evaluated before the function is
  applied. The function would get the *value* of `z`, and `z` has none
  yet. What `define` needs is the *name* `z`, the symbol itself.
- A primitive gets a list of values and nothing else. `define` must
  change the environment, and nobody hands the environment to a
  primitive.

`(define z 5)` looks like a combination, and it is none. It is a new
kind of expression with an evaluation rule of its own:

> **To evaluate `(define name expression)`:** evaluate the expression in
> the current environment. Bind the name to its value in the first frame
> of the environment. The name itself is not evaluated.

Week 2 had a word for a construct that has an evaluation rule of its
own, which decides whether and when its parts are evaluated: a **special
form**. There the special forms were Python's, `if`, `and`, and `or`, and
we could only describe them. Here we build one.

> A special form of the small Lisp begins with a **keyword**, such as
> `define`. The evaluator must recognise the keyword *before* it
> evaluates anything else.

The rule is a function of the expression and the environment:

```python
def check_form(e, count):
    """Raise a LispError unless the special form e has count parts after its keyword."""
    if len(operands(e)) != count:
        raise LispError("wrong number of parts in " + to_lisp(e))

def eval_define(e, env):
    """Evaluate (define name expression): bind the name in the first frame of env."""
    check_form(e, 2)
    name, expression = operands(e)
    if not is_symbol(name):
        raise LispError("cannot define " + to_lisp(name))
    env.define(name, lisp_eval(expression, env))
    return name
```

`check_form` is there because a special form can be written wrongly,
and then the mistake is its user's: `(define z)` must be answered with
an error of the language, not with an `IndexError` of Python. Every
expression of the small Lisp has a value, and for a definition we take
the name that was defined.

More special forms will follow, so they get a table, as the operators
did last week. `lisp_eval` looks into the table before it does anything
else with a combination:

```python
SPECIAL_FORMS = {"define": eval_define}

def lisp_eval(e, env):
    """Return the value of the expression e in the environment env."""
    if is_number(e):
        return e
    if is_symbol(e):
        return env.lookup(e)
    if len(e) == 0:
        raise LispError("() has no operator")
    if operator(e) in SPECIAL_FORMS:
        return SPECIAL_FORMS[operator(e)](e, env)
    function = lisp_eval(operator(e), env)
    arguments = [lisp_eval(operand, env) for operand in operands(e)]
    return lisp_apply(function, arguments)
```

This is the final form of `lisp_eval`. It has two new lines, and they
come before the evaluation of the operator and the operands, because a
special form decides for itself which of its parts are evaluated.

The table is the table of operations of Week 11 once more. The operator
of a combination is its tag, `SPECIAL_FORMS` holds one function for
every tag, and `lisp_eval` looks the function up. Its text does not say
which special forms there are. Every special form of this lecture will
be one function and one entry, and none of them will need a change of
`lisp_eval`.

> **Lisp connection.** SICP writes its `eval` as a case analysis with one
> clause for every kind of expression, "for clarity", and adds that most
> Lisp systems dispatch on the type of an expression in the data-directed
> style, so that a new kind of expression needs no change of `eval`.
> Exercise 4.3 asks for that version and compares it with the `deriv` of
> Exercise 2.73, which is a practice problem of Week 11.

The read-eval-print loop is last week's, with the environment as one
more argument:

```python
def rep(line, env):
    """Read the line, evaluate it in env, and print its value or the error in it."""
    try:
        print(to_lisp(lisp_eval(read(line), env)))
    except (LispError, ZeroDivisionError) as problem:
        print("Error:", problem)

def repl(lines, env):
    """Read, evaluate, and print each of the lines in the environment env."""
    for line in lines:
        print("lisp>", line)
        rep(line, env)
```

```python
>>> env = global_frame()
>>> repl(["(define x 3)", "(* x x)", "(define y (+ x 1))", "(define x 10)",
...       "(+ x y)"], env)
lisp> (define x 3)
x
lisp> (* x x)
9
lisp> (define y (+ x 1))
y
lisp> (define x 10)
x
lisp> (+ x y)
14
>>> repl(["(+ x z)", "(define 5 6)", "(define z)", "(define plus +)",
...       "(plus x y)"], env)
lisp> (+ x z)
Error: unknown name: z
lisp> (define 5 6)
Error: cannot define 5
lisp> (define z)
Error: wrong number of parts in (define z)
lisp> (define plus +)
plus
lisp> (plus x y)
14
```

Three things to notice.

**The environment is the memory of the session.** Every line is
evaluated in the same frame, `env`. A definition changes that frame, and
the lines after it see the change. The loop itself remembers nothing.

**A definition binds a value.** `(define y (+ x 1))` evaluates `(+ x 1)`
at once, while `x` is 3, and binds `y` to 4. When `x` is defined again
as 10, `y` is still 4. Python's assignment does the same (Week 1): a
name is bound to a value, not to the expression that produced the
value.

**A primitive is a value.** `(define plus +)` evaluates `+`, gets the
function, and binds a second name to it. Because the operator of a
combination is evaluated like every expression, `(plus x y)` works
without one more line in the interpreter.

### 5. `if`, and what is true

A language needs a way to choose. `(< x y)` gives a truth value, and
`(if test yes no)` uses one:

> **To evaluate `(if test yes no)`:** evaluate the test. If its value is
> not `false`, evaluate `yes`, and its value is the value of the whole
> form. Otherwise evaluate `no`, and its value is the value of the form.
> Only one of `yes` and `no` is evaluated.

The last sentence is why `if` is a special form. We have met this fact
three times: with `if_function` in Week 2, which divided by zero before
its body began, with the delayed evaluation of Week 13, and with the
operator `if` at the end of last week's lecture. A function gets values.
A choice must get *expressions*, so that it can leave one of them alone.
Now the evaluator has a place for that:

```python
def eval_if(e, env):
    """Evaluate (if test yes no): only one of the parts yes and no is evaluated."""
    check_form(e, 3)
    test, yes, no = operands(e)
    if lisp_eval(test, env) is not False:
        return lisp_eval(yes, env)
    return lisp_eval(no, env)
```

```python
>>> SPECIAL_FORMS["if"] = eval_if
>>> env = global_frame()
>>> repl(["(define x 10)", "(define y 4)", "(< y x)", "(if (< y x) y x)"], env)
lisp> (define x 10)
x
lisp> (define y 4)
y
lisp> (< y x)
true
lisp> (if (< y x) y x)
4
>>> repl(["(if (= x 10) 1 (/ 1 0))", "(if (/ 1 0) 1 2)", "(if (< x y) 1)"], env)
lisp> (if (= x 10) 1 (/ 1 0))
1
lisp> (if (/ 1 0) 1 2)
Error: division by zero
lisp> (if (< x y) 1)
Error: wrong number of parts in (if (< x y) 1)
>>> repl(["((if (< x y) + *) 2 3)", "(not (< x y))",
...       "(define big (if (> x y) x y))", "big"], env)
lisp> ((if (< x y) + *) 2 3)
6
lisp> (not (< x y))
true
lisp> (define big (if (> x y) x y))
big
lisp> big
10
```

`lisp_eval` did not change: the language grew by one entry of a table.
In the fifth line the division by zero stands in the part that is not
chosen, and nothing happens. In the sixth it is the test, which is
always evaluated. In the eighth line an `if` stands in the place of the
operator: its value is the function `*`, and that function is applied.

**What is true?** The rule says "if its value is not `false`". That is a
decision about the language, and now it is ours to make. Python counts
0 and `None` as false (Week 2), and also the empty string and every
empty collection. Scheme counts one value as false, `false` itself, and
everything else as true. We follow Scheme:

```python
>>> repl(["(if 0 1 2)", "(if (- x x) 1 2)", "(if false 1 2)", "(if (not 0) 1 2)"], env)
lisp> (if 0 1 2)
1
lisp> (if (- x x) 1 2)
1
lisp> (if false 1 2)
2
lisp> (if (not 0) 1 2)
2
```

The decision is one line of `eval_if`. It says `is not False`, and
`!= False` would be wrong there: for Python `0 == False` is true,
because `False` is the integer 0. With `if lisp_eval(test, env):` we
would have taken Python's rule without writing a word about it. The
primitive `not` follows the same rule from the other side: it returns
`true` for `false`, and `false` for everything else.

`not` can be a primitive, because it always needs the value of its
operand. `and` and `or` cannot, in the small Lisp as in Python: they
stop as soon as the answer is known (Week 2), so they must be able to
leave operands alone. Practice problem 8 adds them as special forms.

#### Try it now [Core live] — what is evaluated? (5 minutes)

Give the answer of the small Lisp to each line. `x` is 10 and `y` is 4,
as above.

```text
1.  (if (< x y) (/ 1 0) (+ 1 1))
2.  (+ 1 (if true 10 20))
3.  (if (if false false true) 1 2)
4.  (if (- y 4) 3 5)
5.  (if true 1 (define w 5))
6.  w
7.  (if true (define v 5) 1)
8.  (* v v)
```

<details>
<summary>Reveal solution</summary>

```python
>>> repl(["(if (< x y) (/ 1 0) (+ 1 1))", "(+ 1 (if true 10 20))"], env)
lisp> (if (< x y) (/ 1 0) (+ 1 1))
2
lisp> (+ 1 (if true 10 20))
11
>>> repl(["(if (if false false true) 1 2)", "(if (- y 4) 3 5)"], env)
lisp> (if (if false false true) 1 2)
1
lisp> (if (- y 4) 3 5)
3
>>> repl(["(if true 1 (define w 5))", "w", "(if true (define v 5) 1)", "(* v v)"], env)
lisp> (if true 1 (define w 5))
1
lisp> w
Error: unknown name: w
lisp> (if true (define v 5) 1)
v
lisp> (* v v)
25
```

- Item 2: an `if` form is an expression. It has a value, and it may
  stand wherever an expression may stand, as Python's conditional
  expression may.
- Item 3: the test is itself an `if` form, and its value is `true`.
- Item 4: `(- y 4)` is 0, and 0 is not `false`.
- Items 5 and 6: the definition stands in the part that is not chosen.
  It is never evaluated, so `w` is never bound. The form is not even
  looked at: any tuple may stand there.
- Items 7 and 8: here the definition is the part that is chosen. Its
  value is the name `v`, and `v` is bound.

</details>

---

## Hour 2 — Functions

### 6. `lambda`: a function is three things

Python makes a function without a name with a lambda expression
(Week 5): `lambda x: x * x`. In the small Lisp the same function is
written `(lambda (x) (* x x))`: the keyword, the list of the parameters,
and the body, which is one expression.

What is the *value* of this expression? Week 5 gave the answer in two
places. A function is created from its parameters and its body. And the
first part of the environment rule says: "every function has a parent,
the frame in which it was created". So a function is three things, and
an object can hold three things:

```python
class Function:
    """A function of the small Lisp that a lambda expression made."""

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env

    def __repr__(self):
        return to_lisp(("lambda", self.parameters, self.body))

def eval_lambda(e, env):
    """Evaluate (lambda (parameter ...) body): make a function of the small Lisp."""
    check_form(e, 2)
    parameters, body = operands(e)
    ok = isinstance(parameters, tuple) and all([is_symbol(p) for p in parameters])
    if not ok:
        raise LispError("the parameters must be names: " + to_lisp(parameters))
    return Function(parameters, body, env)
```

> **To evaluate `(lambda (parameter ...) body)`:** make a function from
> the parameters, the body, and the current environment. Nothing of the
> body is evaluated.

```python
>>> SPECIAL_FORMS["lambda"] = eval_lambda
>>> env = global_frame()
>>> square = lisp_eval(read("(lambda (x) (* x x))"), env)
>>> square
(lambda (x) (* x x))
>>> square.parameters, square.body, square.env
(('x',), ('*', 'x', 'x'), <global frame>)
```

`lambda` must be a special form, because none of its operands may be
evaluated now. `(x)` is the list of the parameters and no call of `x`.
The body `(* x x)` has no value yet: `x` is not bound to anything. So
the body is kept as it is, as the tuple that the reader made. It is a
piece of program, stored as data inside an object, and it waits there
until the function is called. Python does the same: the body of a `def`
statement is not executed when the function is defined.

The third attribute is the environment in which the lambda expression
was evaluated. Nothing uses it yet. Section 9 shows what it is for.

When a `Function` is displayed, `__repr__` writes the lambda expression
that made it (Week 11). `to_lisp` uses that too, through `str`.

The interpreter can now make a function, and it cannot use one:

```python
>>> lisp_eval(read("((lambda (x) (* x x)) 5)"), env)
Traceback (most recent call last):
  ...
LispError: not a function: (lambda (x) (* x x))
```

`lisp_eval` did its part. It evaluated the operator, which gave the
`Function`, and the operand, which gave 5. Then `lisp_apply` was asked
to apply the one to the other, and it only knows the functions of
Python.

### 7. `lisp_apply`: a call is a new frame

What happens in a call? We have said it since Week 1, and since Week 5
in full: a new frame is made, the parameters are bound to the arguments
in it, and the body is evaluated in the new environment. The parent of
the new frame is the parent of the function.

```python
def lisp_apply(function, arguments):
    """Apply the function to the list of arguments, and return the result."""
    if isinstance(function, Function):
        check_count(len(function.parameters), len(arguments))
        frame = Frame(function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    if callable(function):
        return function(arguments)
    raise LispError("not a function: " + to_lisp(function))
```

This is the final form of `lisp_apply`. Put the environment rule of
Week 5 next to the code.

| The rule of Week 5 | The code |
|---|---|
| Every function has a parent: the frame in which it was created. | `Function(parameters, body, env)` in `eval_lambda` |
| Every frame of a call has a parent: the parent of the function that was called. | `frame = Frame(function.env)` |
| The parameters are bound to the arguments in the new frame. | `frame.define(name, value)` |
| The body is evaluated in the new environment. | `lisp_eval(function.body, frame)` |
| To find the value of a name, look in the current frame, then in its parent, and so on. | `Frame.lookup` |

In Week 5 these sentences told us how to draw a picture. Here each of
them is one line of a program, and the program does what the picture
showed.

```python
>>> env = global_frame()
>>> repl(["((lambda (x) (* x x)) 5)", "(define square (lambda (x) (* x x)))",
...       "(square 4)", "(square (square 3))", "square"], env)
lisp> ((lambda (x) (* x x)) 5)
25
lisp> (define square (lambda (x) (* x x)))
square
lisp> (square 4)
16
lisp> (square (square 3))
81
lisp> square
(lambda (x) (* x x))
>>> repl(["(define x 10)", "(square 3)", "x", "(square)", "(square 1 2)",
...       "(lambda x x)"], env)
lisp> (define x 10)
x
lisp> (square 3)
9
lisp> x
10
lisp> (square)
Error: wrong number of arguments: 1 needed, 0 given
lisp> (square 1 2)
Error: wrong number of arguments: 1 needed, 2 given
lisp> (lambda x x)
Error: the parameters must be names: x
```

Follow `(square 4)` through the two functions.

1. `lisp_eval` gets the combination and the global frame. It evaluates
   the operator: the symbol `square` is looked up, and its value is the
   `Function`. It evaluates the operand: 4.
2. `lisp_apply` gets the function and `[4]`. It makes a frame whose
   parent is the global frame, binds `x` to 4 in it, and calls
   `lisp_eval` with the body `(* x x)` and the new frame.
3. `lisp_eval` evaluates `(* x x)` in the new frame. `*` is not bound
   there, so `lookup` goes to the parent and finds the primitive. `x` is
   found at once, twice. `lisp_apply` gets the primitive and `[4, 4]`,
   and Python computes 16.

No line of the session defines the name `x` globally before `(square
4)`, and the body finds `x` all the same: in the frame of the call. In
the second part of the session a global `x` exists. `(square 3)` is 9,
and the global `x` is 10 before and after: the parameter lives in the
frame of the call, and that frame is gone from every chain when the call
has returned.

<!-- figure: trace
objects: yes
class: LispError
class: Frame
class: Function
function: to_lisp
function: is_number
function: is_symbol
function: operator
function: operands
function: product
function: check_count
function: lisp_eval
function: lisp_apply
given: to_lisp, is_number, is_symbol, operator, operands, product, check_count, __init__, define, lookup, __repr__
program:
    SPECIAL_FORMS = {}
    env = Frame(None)
    env.define("*", product)
    env.define("square", Function(("x",), ("*", "x", "x"), env))
run: print(lisp_eval(("square", 4), env))
start: 17
-->

The figure runs the interpreter itself, line by line, on `(square 4)`.
It holds two kinds of frames, and they must not be mixed up.

- The part **Frames** shows the frames of *Python*, in which our own
  functions run. Watch them pile up: `lisp_eval` for the combination,
  then `lisp_apply`, then `lisp_eval` again for the body.
- The part **Objects** shows the frames of the *small Lisp*. They are
  objects that our program makes. At the line
  `frame = Frame(function.env)` a new `Frame` appears, its `parent`
  leads to the global frame, and the next line puts `x` into it.

The third frame of Python then has this new object as its `env`: the
body is evaluated in the frame of the call.

**A shorter way to define a function.** A definition of a function is so
common that Lisp has a second form of `define` for it:

```text
(define (square x) (* x x))        means        (define square (lambda (x) (* x x)))
```

The first operand is then a list, the name followed by the parameters.
The interpreter does not need a new rule for this form. It can *rewrite*
the expression into the long form, and the long form it knows already:

```python
def eval_define(e, env):
    """Evaluate (define name expression) or (define (name parameter ...) body)."""
    check_form(e, 2)
    target, expression = operands(e)
    if isinstance(target, tuple) and len(target) > 0:
        name = target[0]
        expression = ("lambda", target[1:], expression)
    else:
        name = target
    if not is_symbol(name):
        raise LispError("cannot define " + to_lisp(name))
    env.define(name, lisp_eval(expression, env))
    return name
```

```python
>>> SPECIAL_FORMS["define"] = eval_define
>>> repl(["(define (cube x) (* x x x))", "cube", "(cube 3)",
...       "(define (hypot2 a b) (+ (square a) (square b)))", "(hypot2 3 4)"], env)
lisp> (define (cube x) (* x x x))
cube
lisp> cube
(lambda (x) (* x x x))
lisp> (cube 3)
27
lisp> (define (hypot2 a b) (+ (square a) (square b)))
hypot2
lisp> (hypot2 3 4)
25
```

Two remarks on this small function.

- The line `expression = ("lambda", target[1:], expression)` builds an
  expression that the user never typed, and the next lines evaluate it.
  An expression is data, so a program can make one. A form that the
  interpreter turns into other forms is called a **derived expression**.
  It costs no new rule of evaluation, and practice problems 4 and 7
  write two more of them.
- The table needs the line `SPECIAL_FORMS["define"] = eval_define`. A
  dictionary holds values, and the entry was bound to the *old*
  function. Defining a new function under the same name does not change
  an entry that was made before.

Python's `def` statement is this short form. `def square(x): return x *
x` makes a function and binds the name `square` to it, in one step,
which is what Week 1 said about it.

#### Try it now [Core live] — the frames of three calls (5 minutes)

```text
(define (square x) (* x x))
(define (sum-of-squares a b) (+ (square a) (square b)))
(sum-of-squares 3 4)
```

Before you run it, answer on paper. How many frames does the third line
create? What does each of them bind, and what is its parent? In which
frame is `*` found, and from which frames does the search for it start?

<details>
<summary>Reveal solution</summary>

```python
>>> env = global_frame()
>>> repl(["(define (square x) (* x x))",
...       "(define (sum-of-squares a b) (+ (square a) (square b)))",
...       "(sum-of-squares 3 4)"], env)
lisp> (define (square x) (* x x))
square
lisp> (define (sum-of-squares a b) (+ (square a) (square b)))
sum-of-squares
lisp> (sum-of-squares 3 4)
25
>>> env.lookup("square").env, env.lookup("sum-of-squares").env
(<global frame>, <global frame>)
```

The line creates three frames, one for every call of a function of the
user.

```text
f1: (sum-of-squares 3 4)   a → 3, b → 4    parent: the global frame
f2: (square a)             x → 3           parent: the global frame
f3: (square b)             x → 4           parent: the global frame
```

The frames of `square` are created while `f1` is the current frame,
because the body of `sum-of-squares` is evaluated there. Their parent is
the global frame all the same: both functions were created there, as
the last line of the session shows, and the parent of a call is the
parent of the function. So the body of `square` cannot see `a` and `b`.

`*` is bound in the global frame only. The search starts in `f2` and in
`f3`, where `(* x x)` is evaluated, and goes one step up. `+` is looked
up from `f1`.

</details>

### 8. The cycle of `lisp_eval` and `lisp_apply`

A function of the small Lisp can call itself.

```python
>>> env = global_frame()
>>> repl(["(define (fact n) (if (= n 0) 1 (* n (fact (- n 1)))))",
...       "(fact 5)", "(fact 20)"], env)
lisp> (define (fact n) (if (= n 0) 1 (* n (fact (- n 1)))))
fact
lisp> (fact 5)
120
lisp> (fact 20)
2432902008176640000
```

We wrote nothing for recursion, and nothing was missing. When the body
of `fact` is evaluated, the symbol `fact` in it is a name like `n` and
`*`. It is looked up in the frame of the call, is not found there, and
is found in the parent, the global frame, where `define` put it. When
the lambda expression was evaluated, `fact` was not bound yet. That did
no harm, because the body was not evaluated then.

Here is everything that happens for `(fact 1)`, with one line for every
call of the two functions that has a combination or a function of the
user to work on.

```text
lisp_eval   (fact 1)                              in the global frame
lisp_apply  fact to [1]                           new frame f1: n → 1
lisp_eval   (if (= n 0) 1 (* n (fact (- n 1))))   in f1
lisp_eval   (= n 0)                               in f1, false
lisp_eval   (* n (fact (- n 1)))                  in f1
lisp_eval   (fact (- n 1))                        in f1
lisp_eval   (- n 1)                               in f1, 0
lisp_apply  fact to [0]                           new frame f2: n → 0
lisp_eval   (if (= n 0) 1 (* n (fact (- n 1))))   in f2
lisp_eval   (= n 0)                               in f2, true
                                                  the value of the if form in f2 is 1
lisp_apply  * to [1, 1]                           1, the value of (fact 1)
```

The two functions call each other in turn:

```text
              an expression and an environment
                            │
                        lisp_eval  ◄──────────────────────┐
                            │                             │
              a function and its arguments      the body of the function
                            │                     and a new frame
                        lisp_apply  ──────────────────────┘
```

`lisp_eval` turns a combination into a function and arguments, and
hands them to `lisp_apply`. `lisp_apply` turns a function of the user
and its arguments into an expression and an environment, and hands them
to `lisp_eval`. Each makes the problem a little smaller for the other.
The turning ends at the leaves: a number, a name, or a primitive, where
Python does the work. This is the **eval/apply cycle**. It is the whole
interpreter: the reader in front of it and the printing behind it are
small things.

Both `f1` and `f2` have the global frame as their parent. The frames of
a recursion are not nested inside each other. Each is a child of the
frame in which `fact` was created, and each has its own `n`.

**How deep can it go?** One call in the small Lisp is several calls in
Python: `lisp_eval`, `lisp_apply`, `lisp_eval` again for the body, the
function of the special form, and so on. The recursion of the program
is carried by the recursion of the interpreter, and Python limits the
depth of its calls (Week 4). A program that calls itself without end
would stop the interpreter with a traceback. That is a mistake of the
user of the language, so `rep` gets one more clause:

```python
def rep(line, env):
    """Read the line, evaluate it in env, and print its value or the error in it."""
    try:
        print(to_lisp(lisp_eval(read(line), env)))
    except (LispError, ZeroDivisionError) as problem:
        print("Error:", problem)
    except RecursionError:
        print("Error: too many nested calls")
```

```python
>>> repl(["(define (forever n) (forever (+ n 1)))", "(forever 0)", "(fact 6)"], env)
lisp> (define (forever n) (forever (+ n 1)))
forever
lisp> (forever 0)
Error: too many nested calls
lisp> (fact 6)
720
```

`(fact 100)` works, and `(fact 500)` is too deep. The exact limit
depends on the version of Python.

#### Try it now [Core live] — three functions in the small Lisp (6 minutes)

Write these functions in the small Lisp, and try them with `repl`.

1. `(sum-to n)`, the sum 1 + 2 + … + n, which is 0 for n = 0.
2. `(power b n)`, the number b multiplied n times by itself, for a whole
   number n that is not negative.
3. `(fib n)`, the Fibonacci number of Week 8: `(fib 0)` is 0, `(fib 1)`
   is 1, and every later one is the sum of the two before it.

How many frames does `(sum-to 3)` create?

<details>
<summary>Reveal solution</summary>

```python
>>> env = global_frame()
>>> repl(["(define (sum-to n) (if (= n 0) 0 (+ n (sum-to (- n 1)))))",
...       "(define (power b n) (if (= n 0) 1 (* b (power b (- n 1)))))",
...       "(define (fib n) (if (< n 2) n (+ (fib (- n 1)) (fib (- n 2)))))"], env)
lisp> (define (sum-to n) (if (= n 0) 0 (+ n (sum-to (- n 1)))))
sum-to
lisp> (define (power b n) (if (= n 0) 1 (* b (power b (- n 1)))))
power
lisp> (define (fib n) (if (< n 2) n (+ (fib (- n 1)) (fib (- n 2)))))
fib
>>> repl(["(sum-to 10)", "(power 2 10)", "(fib 10)", "(power 2 0.5)"], env)
lisp> (sum-to 10)
55
lisp> (power 2 10)
1024
lisp> (fib 10)
55
lisp> (power 2 0.5)
Error: too many nested calls
```

These are the functions of Weeks 4 and 8 in another notation. The case
analysis is an `if` form, and the recursive call stands inside the
operand of a combination.

`(sum-to 3)` creates four frames, for `n` equal to 3, 2, 1, and 0. All
four have the global frame as their parent.

The last line is the mistake of Week 4 once more: with 0.5 the number
`n` never becomes 0, and the recursion does not end. The interpreter
reports it and goes on.

</details>

### 9. Functions that return functions

The third attribute of a `Function` has waited since section 6. Here is
the example of Week 5 that needs it.

```python
>>> env = global_frame()
>>> repl(["(define (make-adder n) (lambda (k) (+ n k)))",
...       "(define add3 (make-adder 3))", "(add3 4)", "((make-adder 10) 5)",
...       "add3", "n"], env)
lisp> (define (make-adder n) (lambda (k) (+ n k)))
make-adder
lisp> (define add3 (make-adder 3))
add3
lisp> (add3 4)
7
lisp> ((make-adder 10) 5)
15
lisp> add3
(lambda (k) (+ n k))
lisp> n
Error: unknown name: n
```

The value of `add3` is a function whose body is `(+ n k)`. The body
names `n`, and no `n` exists in the global frame, as the last line
shows. Where is the 3?

```python
>>> add3 = env.lookup("add3")
>>> add3.env
<frame n=3>
>>> add3.env.parent
<global frame>
```

Follow the two steps.

- `(make-adder 3)` is a call. `lisp_apply` makes a frame, binds `n` to 3
  in it, and evaluates the body of `make-adder` there. The body is a
  lambda expression, and `eval_lambda` makes a function from the
  parameters, the body, and *the current environment*, which is the
  frame of this call. The function is returned, and `define` binds
  `add3` to it.
- `(add3 4)` is a call of that function. `lisp_apply` makes a frame for
  `k`, and its parent is `add3.env`: the frame in which `n` is 3. So
  `(+ n k)` finds `k` in the new frame, `n` one step up, and `+` two
  steps up.

The call `(make-adder 3)` has returned long ago, and its frame is still
there, because the function that it returned holds on to it. No name of
the global frame leads to this frame. The only way to it is through the
function. A function together with the environment in which it was
created is a **closure** (Week 5). In the interpreter this is the plain
truth: a `Function` is an object with an attribute `env`.

<!-- figure: trace
objects: yes
class: LispError
class: Frame
class: Function
function: to_lisp
function: is_number
function: is_symbol
function: operator
function: operands
function: check_form
function: check_count
function: eval_define
function: eval_lambda
function: lisp_eval
function: lisp_apply
given: to_lisp, is_number, is_symbol, operator, operands, check_form, check_count, eval_define, eval_lambda, lisp_eval, lisp_apply, __init__, define, lookup, __repr__
program:
    SPECIAL_FORMS = {"define": eval_define, "lambda": eval_lambda}
    env = Frame(None)
    env.define("+", sum)
    adder = ("lambda", ("k",), ("+", "n", "k"))
    lisp_eval(("define", ("make-adder", "n"), adder), env)
    lisp_eval(("define", "add3", ("make-adder", 3)), env)
    lisp_eval(("define", "add10", ("make-adder", 10)), env)
run: print(lisp_eval(("add3", 4), env), lisp_eval(("add10", 4), env))
start: 19
-->

The figure makes these definitions, one in each step, and draws the
objects of the interpreter after each of them. Each call of
`make-adder` leaves a frame behind: one in which `n` is 3, and one in
which `n` is 10. The two functions that it returned have the same
parameters and the same body, and they differ in one attribute, `env`.
This is the picture that Week 5 drew with dashed frames, and here it is
drawn from the data of a running program.

Functions as arguments need nothing new either:

```python
>>> repl(["(define (square x) (* x x))",
...       "(define (compose f g) (lambda (x) (f (g x))))",
...       "((compose square add3) 2)",
...       "(define (twice f) (lambda (x) (f (f x))))",
...       "((twice square) 3)", "(((twice twice) add3) 0)"], env)
lisp> (define (square x) (* x x))
square
lisp> (define (compose f g) (lambda (x) (f (g x))))
compose
lisp> ((compose square add3) 2)
25
lisp> (define (twice f) (lambda (x) (f (f x))))
twice
lisp> ((twice square) 3)
81
lisp> (((twice twice) add3) 0)
12
```

In `((compose square add3) 2)` the operator is itself a combination. It
is evaluated like every operator, and its value is a function whose
environment binds `f` to `square` and `g` to `add3`. In the body
`(f (g x))` the operators are the *names* `f` and `g`. They are looked
up, their values are functions, and the functions are applied. That is
all that "the operator is evaluated too" (section 3) means, and it is
all that higher-order functions need.

#### Try it now [Core live] — which `m`? (5 minutes)

Predict the answer to each line.

```text
(define (make-multiplier m) (lambda (x) (* m x)))
(define double (make-multiplier 2))
(define m 100)
(double 5)
((make-multiplier (double 2)) 3)
(define (flip f) (lambda (a b) (f b a)))
((flip -) 1 10)
```

<details>
<summary>Reveal solution</summary>

```python
>>> env = global_frame()
>>> repl(["(define (make-multiplier m) (lambda (x) (* m x)))",
...       "(define double (make-multiplier 2))", "(define m 100)", "(double 5)",
...       "((make-multiplier (double 2)) 3)"], env)
lisp> (define (make-multiplier m) (lambda (x) (* m x)))
make-multiplier
lisp> (define double (make-multiplier 2))
double
lisp> (define m 100)
m
lisp> (double 5)
10
lisp> ((make-multiplier (double 2)) 3)
12
>>> repl(["(define (flip f) (lambda (a b) (f b a)))", "((flip -) 1 10)"], env)
lisp> (define (flip f) (lambda (a b) (f b a)))
flip
lisp> ((flip -) 1 10)
9
```

`(double 5)` is 10 and not 500. The body `(* m x)` is evaluated in a
frame whose parent is the frame of `(make-multiplier 2)`, where `m` is
2. The search finds that `m` first and never reaches the global one.
The global `m` was even defined *after* `double`, and it makes no
difference: what counts is the chain of frames, and that chain was
fixed when the function was created.

`(flip -)` is a function of two arguments that calls `-` with the
arguments in the other order: 10 − 1.

</details>

---

## Hour 3 — A language of our own

### 10. `quote`: expressions as data

Every expression so far is evaluated, or it is a part of a special form
that decides about it. How can a program speak *about* a symbol or a
list, without asking for its value? Python has quotation marks for
that: `x` is a name, and `"x"` is a piece of data. Lisp has a special
form:

> **To evaluate `(quote expression)`:** the value is the expression
> itself. It is not evaluated.

```python
def eval_quote(e, env):
    """Evaluate (quote expression): the value is the expression itself."""
    check_form(e, 1)
    return operands(e)[0]
```

```python
>>> SPECIAL_FORMS["quote"] = eval_quote
>>> env = global_frame()
>>> repl(["(define x 3)", "x", "(quote x)", "(+ x 1)", "(quote (+ x 1))",
...       "(quote (1 2 3))"], env)
lisp> (define x 3)
x
lisp> x
3
lisp> (quote x)
x
lisp> (+ x 1)
4
lisp> (quote (+ x 1))
(+ x 1)
lisp> (quote (1 2 3))
(1 2 3)
```

The value of `(quote x)` is the symbol `x`, and the value of
`(quote (1 2 3))` is the tuple that the reader built for `(1 2 3)`. So
the small Lisp has two more kinds of values, **symbols** and **lists**,
and it got them for three lines of Python, because the reader had made
them all along.

A list needs functions that take it apart and build it. They are
primitives, with the names that Lisp has always used (Week 6):

```python
def car(s):
    """Return the first item of the list s."""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("car needs a list that is not empty: " + to_lisp(s))
    return s[0]

def cdr(s):
    """Return the list of the items of s after the first."""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("cdr needs a list that is not empty: " + to_lisp(s))
    return s[1:]

def cons(x, s):
    """Return the list that has x in front of the items of the list s."""
    if not isinstance(s, tuple):
        raise LispError("cons needs a list as its second argument: " + to_lisp(s))
    return (x,) + s
```

```python
>>> BUILT_IN["nil"] = ()
>>> BUILT_IN["car"] = exactly(1, car)
>>> BUILT_IN["cdr"] = exactly(1, cdr)
>>> BUILT_IN["cons"] = exactly(2, cons)
>>> BUILT_IN["list"] = tuple
>>> BUILT_IN["null?"] = exactly(1, lambda s: s == ())
>>> env = global_frame()
>>> repl(["(car (quote (a b c)))", "(cdr (quote (a b c)))", "(cons 1 (quote (2 3)))",
...       "(list 1 (+ 1 1) (quote three))", "(cons 1 nil)", "(null? nil)",
...       "(null? (list 1))", "(car nil)", "(cons 1 2)"], env)
lisp> (car (quote (a b c)))
a
lisp> (cdr (quote (a b c)))
(b c)
lisp> (cons 1 (quote (2 3)))
(1 2 3)
lisp> (list 1 (+ 1 1) (quote three))
(1 2 three)
lisp> (cons 1 nil)
(1)
lisp> (null? nil)
true
lisp> (null? (list 1))
false
lisp> (car nil)
Error: car needs a list that is not empty: ()
lisp> (cons 1 2)
Error: cons needs a list as its second argument: 2
```

`car` and `cdr` are the `first` and `rest` of Weeks 6 and 7. `nil` is a
name for the empty list. `list` is an ordinary function: its operands
are evaluated, so `(list 1 (+ 1 1) (quote three))` holds a 2 and the
symbol `three`. The primitive behind it is Python's `tuple`, which
turns the list of the arguments into a tuple. The question mark in
`null?` is part of the name: to the reader every token that is no
number is a symbol.

> **Lisp connection.** Scheme writes `'x` for `(quote x)`: its reader
> turns the short form into the long one, so the evaluator sees `quote`
> only. In a real Lisp a list is a chain of pairs, as in Week 7, and
> `(cons 1 2)` is a pair that is no list. Our lists are tuples of
> Python, so `cons` copies the items, and it refuses a second argument
> that is no list. For programs that keep to lists the two behave
> alike.

**A program is a list.** Look at what `quote` gives when its operand is
an expression of the language.

```python
>>> repl(["(define e (quote (+ 1 2)))", "(car e)", "(cdr e)",
...       "(cons (quote *) (cdr e))"], env)
lisp> (define e (quote (+ 1 2)))
e
lisp> (car e)
+
lisp> (cdr e)
(1 2)
lisp> (cons (quote *) (cdr e))
(* 1 2)
```

`e` is a list of three items, and its first item is the symbol `+`. It
is also an expression of the language. A program of the small Lisp has
taken an expression apart and built another one, with the same
functions that it uses for a list of numbers. In Week 9 Python programs
worked on expressions that were nested tuples. Here the expressions
that the program works on are written in the *same* notation as the
program itself. That is what the parentheses of Lisp are for.

> **Supporting.** `quote` holds the evaluation back, and one more
> primitive sets it going: `eval` evaluates a value as an expression. It
> must know an environment, so it is made inside `global_frame`, where
> the lambda expression of Python can remember the frame (Week 5):
>
> ```python
> def global_frame():
>     """Return a new global frame that binds the names of the table BUILT_IN."""
>     frame = Frame(None)
>     for name in BUILT_IN:
>         frame.define(name, BUILT_IN[name])
>     frame.define("eval", exactly(1, lambda e: lisp_eval(e, frame)))
>     return frame
> ```
>
> ```python
> >>> env = global_frame()
> >>> repl(["(define e (quote (+ 1 2)))", "(eval e)",
> ...       "(eval (cons (quote *) (cdr e)))"], env)
> lisp> (define e (quote (+ 1 2)))
> e
> lisp> (eval e)
> 3
> lisp> (eval (cons (quote *) (cdr e)))
> 2
> ```
>
> The program built the expression `(* 1 2)` and then ran it. Python
> has a function `eval` as well. It takes a string, because a Python
> program is a text. Lisp's takes a list, because a Lisp program is a
> list.

#### Try it now [Core live] — evaluated or not? (4 minutes)

Give the answer of the small Lisp to each line.

```text
1.  (car (cdr (quote (a b c))))
2.  (cdr (cdr (quote (a b))))
3.  (cons (quote a) (cons (quote b) nil))
4.  (list (quote +) 1 (+ 1 1))
5.  (quote (car (quote (a b))))
6.  (car (quote (quote a)))
7.  (car (quote a))
```

<details>
<summary>Reveal solution</summary>

```python
>>> repl(["(car (cdr (quote (a b c))))", "(cdr (cdr (quote (a b))))",
...       "(cons (quote a) (cons (quote b) nil))", "(list (quote +) 1 (+ 1 1))"], env)
lisp> (car (cdr (quote (a b c))))
b
lisp> (cdr (cdr (quote (a b))))
()
lisp> (cons (quote a) (cons (quote b) nil))
(a b)
lisp> (list (quote +) 1 (+ 1 1))
(+ 1 2)
>>> repl(["(quote (car (quote (a b))))", "(car (quote (quote a)))",
...       "(car (quote a))"], env)
lisp> (quote (car (quote (a b))))
(car (quote (a b)))
lisp> (car (quote (quote a)))
quote
lisp> (car (quote a))
Error: car needs a list that is not empty: a
```

- Item 4: `list` evaluates its operands. The first is quoted and gives
  the symbol `+`, the last is evaluated and gives 2. The value is a list
  that is also an expression.
- Item 5: nothing inside a `quote` form is evaluated, also no `car` and
  no other `quote`.
- Item 6: the value of `(quote (quote a))` is the list `(quote a)`, a
  list of two symbols, and its first item is the symbol `quote`. As
  data, a keyword is a symbol like any other.
- Item 7: the value of `(quote a)` is a symbol, and a symbol has no
  first item.

</details>

### 11. Programs in the small Lisp

The language has numbers, names, choices, functions, and lists. That is
enough for real programs, and a real program is longer than one line.
A program is a text with several expressions, so we need a function
that evaluates all of them:

```python
def run(program, env):
    """Evaluate every expression of the text program, and return the last value."""
    tokens = tokenize(program)
    value = None
    while len(tokens) > 0:
        value = lisp_eval(read_from(tokens), env)
    return value
```

`read_from` takes one expression from the front of the tokens, and the
loop goes on until no token is left. A string in triple quotes, which we
know from docstrings, may run over several lines:

```python
LIST_FUNCTIONS = """
(define (length s)
  (if (null? s) 0 (+ 1 (length (cdr s)))))

(define (sum s)
  (if (null? s) 0 (+ (car s) (sum (cdr s)))))

(define (map f s)
  (if (null? s)
      nil
      (cons (f (car s)) (map f (cdr s)))))

(define (range a b)
  (if (< a b) (cons a (range (+ a 1) b)) nil))
"""
```

```python
>>> env = global_frame()
>>> run(LIST_FUNCTIONS, env)
'range'
>>> repl(["(range 1 6)", "(length (quote (a b c)))",
...       "(map (lambda (x) (* x x)) (range 1 6))",
...       "(sum (map (lambda (x) (* x x)) (range 1 6)))"], env)
lisp> (range 1 6)
(1 2 3 4 5)
lisp> (length (quote (a b c)))
3
lisp> (map (lambda (x) (* x x)) (range 1 6))
(1 4 9 16 25)
lisp> (sum (map (lambda (x) (* x x)) (range 1 6)))
55
```

The value of `run` is the value of the last expression, here the name
of the last definition. Then the session uses the four functions.

Stop for a moment at `map`. It is the function of Week 7, written with
the recursion of Week 4 and the functions as arguments of Week 5. It is
not part of the interpreter. No line of Python knows about it: it is a
tuple that the reader made, stored in a `Function`, and it runs because
`lisp_eval` and `lisp_apply` hand expressions and functions to each
other. The spaces and the line ends in the text are for the human
reader. The tokenizer throws them away, and the parentheses alone say
what belongs together.

**A sequence of expressions.** The body of a function is one
expression. Sometimes one wants several, for instance a definition and
then a computation that uses it. One more special form makes one
expression out of many:

> **To evaluate `(begin expression ...)`:** evaluate the expressions in
> order. The value of the last one is the value of the form.

```python
def eval_begin(e, env):
    """Evaluate (begin expression ...): the value is that of the last expression."""
    if len(operands(e)) == 0:
        raise LispError("wrong number of parts in " + to_lisp(e))
    for part in operands(e)[:-1]:
        lisp_eval(part, env)
    return lisp_eval(operands(e)[-1], env)
```

```python
>>> SPECIAL_FORMS["begin"] = eval_begin
>>> program = """
... (define (hypot2 a b)
...   (begin
...     (define (square x) (* x x))
...     (+ (square a) (square b))))
... """
>>> run(program, env)
'hypot2'
>>> repl(["(hypot2 3 4)", "square"], env)
lisp> (hypot2 3 4)
25
lisp> square
Error: unknown name: square
```

The inner `define` is evaluated while the body of `hypot2` runs, in the
frame of that call, and `define` binds in the first frame of its
environment. So `square` is a local name: it exists in the frame of the
call and nowhere else. Python does the same with a `def` statement
inside a function (Week 5), and for the same reason.

The interpreter is complete. Count what it took: a reader of some
thirty lines, two classes, five special forms of a few lines each, the
two functions `lisp_eval` and `lisp_apply`, and a table of primitives.
The example program `lisp.py` holds all of it in one file, with a loop
that reads from the keyboard.

#### Try it now [Core live] — two more list functions (6 minutes)

Write these in the small Lisp and add them with `run`.

1. `(filter keep? s)`: the list of the items of `s` for which the
   function `keep?` returns a true value, in their order.
2. `(append s t)`: the list of the items of `s` followed by the items of
   `t`.

```text
>>> repl(["(filter (lambda (x) (> x 2)) (range 0 6))",
...       "(append (quote (a b)) (quote (c d)))"], env)
lisp> (filter (lambda (x) (> x 2)) (range 0 6))
(3 4 5)
lisp> (append (quote (a b)) (quote (c d)))
(a b c d)
```

<details>
<summary>Reveal solution</summary>

```python
>>> more = """
... (define (filter keep? s)
...   (if (null? s)
...       nil
...       (if (keep? (car s))
...           (cons (car s) (filter keep? (cdr s)))
...           (filter keep? (cdr s)))))
...
... (define (append s t)
...   (if (null? s) t (cons (car s) (append (cdr s) t))))
... """
>>> run(more, env)
'append'
>>> repl(["(filter (lambda (x) (> x 2)) (range 0 6))",
...       "(append (quote (a b)) (quote (c d)))"], env)
lisp> (filter (lambda (x) (> x 2)) (range 0 6))
(3 4 5)
lisp> (append (quote (a b)) (quote (c d)))
(a b c d)
```

`filter` has three cases, and the language has only `if`, so one `if`
stands inside the other. Scheme has the form `cond` for a case analysis
with more than two cases (Week 2), and practice problem 7 turns it into
nested `if` forms. `append` does not look at `t` at all: it puts the
items of `s` in front of it, one `cons` for each.

</details>

### 12. Lexical scope and dynamic scope

One line of `lisp_apply` deserves a second look: `frame =
Frame(function.env)`. It says that the frame of a call hangs under the
frame in which the function was *created*. Week 5 tested this rule in
Python with a small experiment, and the same experiment runs in the
small Lisp:

```python
>>> experiment = ["(define n 100)", "(define (show-n) n)",
...               "(define (caller n) (show-n))", "(caller 5)"]
>>> repl(experiment, global_frame())
lisp> (define n 100)
n
lisp> (define (show-n) n)
show-n
lisp> (define (caller n) (show-n))
caller
lisp> (caller 5)
100
```

`show-n` is called while the frame of `(caller 5)` is the current
frame, and in that frame `n` is 5. But the frame of the call of
`show-n` hangs under the global frame, where `show-n` was created, and
there `n` is 100.

A language could have the other rule: hang the frame of a call under
the frame from which the function was *called*. To try it, `lisp_apply`
must know that frame, so `lisp_eval` passes its environment on. The
experiment needs a change in one line of each function, and a switch:

```python
DYNAMIC = False

def lisp_eval(e, env):
    """Return the value of the expression e in the environment env."""
    if is_number(e):
        return e
    if is_symbol(e):
        return env.lookup(e)
    if len(e) == 0:
        raise LispError("() has no operator")
    if operator(e) in SPECIAL_FORMS:
        return SPECIAL_FORMS[operator(e)](e, env)
    function = lisp_eval(operator(e), env)
    arguments = [lisp_eval(operand, env) for operand in operands(e)]
    return lisp_apply(function, arguments, env)

def lisp_apply(function, arguments, env):
    """Apply the function to the arguments. env is the environment of the call."""
    if isinstance(function, Function):
        check_count(len(function.parameters), len(arguments))
        frame = Frame(env if DYNAMIC else function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    if callable(function):
        return function(arguments)
    raise LispError("not a function: " + to_lisp(function))
```

```python
>>> DYNAMIC = True
>>> repl(experiment, global_frame())
lisp> (define n 100)
n
lisp> (define (show-n) n)
show-n
lisp> (define (caller n) (show-n))
caller
lisp> (caller 5)
5
```

The same program, and another answer. The two rules have names.

> **Lexical scope:** a name that the frame of a call does not bind is
> looked up in the environment in which the function was *created*.
>
> **Dynamic scope:** it is looked up in the environment from which the
> function was *called*.

The figure makes the frames of the experiment by hand. `g` is the
global frame, and `call` is the frame of `(caller 5)`. The call of
`show-n` gets a frame without bindings, and the figure makes that frame
twice. `lexical` hangs under the frame in which `show-n` was created,
and `dynamic` under the frame from which it was called. The one line of
`lisp_apply` chooses between these two. Then `lookup` walks from each
of them to its parent, and finds another `n`.

<!-- figure: trace
objects: yes
class: LispError
class: Frame
given: Frame.__init__, Frame.define, Frame.__repr__
program:
    g = Frame(None)
    g.define("n", 100)
    call = Frame(g)
    call.define("n", 5)
    lexical = Frame(g)
    dynamic = Frame(call)
run: print(lexical.lookup("n"), dynamic.lookup("n"))
start: 3
-->

With lexical scope you can see which binding a name refers to by
reading the text of the program, outward from the place where the name
stands (Week 5). With dynamic scope the text is not enough: you must
know who calls the function, and that can differ from call to call.
`show-n` is the same function in both runs. Under the dynamic rule its
value depends on a parameter of *another* function, which happens to
have the name `n`. Rename that parameter, and `show-n` answers
differently. No function is safe from its callers.

The second loss is larger. Here is `make-adder` under the dynamic rule:

```python
>>> repl(["(define (make-adder n) (lambda (k) (+ n k)))", "((make-adder 3) 4)",
...       "(define n 1000)", "((make-adder 3) 4)"], global_frame())
lisp> (define (make-adder n) (lambda (k) (+ n k)))
make-adder
lisp> ((make-adder 3) 4)
Error: unknown name: n
lisp> (define n 1000)
n
lisp> ((make-adder 3) 4)
1004
>>> DYNAMIC = False
```

The function that `(make-adder 3)` returns is called from the global
frame, so the frame of its call hangs under the global frame. The frame
in which `n` is 3 is in no chain any more, and the 3 is lost. Then a
global `n` appears, and the function quietly adds 1000. A function that
is returned from a function cannot take its environment with it:
without lexical scope there are no closures, and everything that Weeks
5, 10, and 13 built on them is gone.

Both rules are one line of an interpreter. That is why this section
could be so short, and it is also why the question is worth asking:
the rules of a language are decisions, and somebody made them.

> **Lisp connection.** The first Lisp, described by John McCarthy in
> 1960, had dynamic scope. He later wrote that he had seen this as a
> bug of the first interpreter. Scheme, designed by Gerald Jay Sussman
> and Guy Steele in 1975, made lexical scope the rule for a Lisp, and
> the languages since then, Python among them, have followed. SICP's
> evaluator has the same line as ours: its `apply` extends
> `(procedure-environment procedure)`, the environment that the
> procedure carries.

#### Try it now [Core live] — one program, two rules (5 minutes)

Predict the answers to the last three lines, first with lexical scope
and then with dynamic scope.

```text
(define x 1)
(define (f) x)
(define (g x) (f))
(define (h x) (lambda () x))
(define (k f x) (f))
(g 2)
((h 3))
(k (h 3) 4)
```

<details>
<summary>Reveal solution</summary>

```python
>>> program = """
... (define x 1)
... (define (f) x)
... (define (g x) (f))
... (define (h x) (lambda () x))
... (define (k f x) (f))
... (list (g 2) ((h 3)) (k (h 3) 4))
... """
>>> to_lisp(run(program, global_frame()))
'(1 3 3)'
>>> DYNAMIC = True
>>> to_lisp(run(program, global_frame()))
'(2 1 4)'
>>> DYNAMIC = False
```

With lexical scope the text decides. The `x` in `f` is the global `x`,
which is 1. The `x` in the lambda expression is the parameter of `h`,
which is 3, wherever the function is called.

With dynamic scope the caller decides. `(f)` is called from the frame
of `(g 2)`, where `x` is 2. `((h 3))` calls the function from the
global frame, where `x` is 1: the 3 is lost. In `(k (h 3) 4)` the same
function is called from the frame of `k`, which binds `x` to 4.

</details>

### 13. What the interpreter says about Python

We built the small Lisp from the rules that Weeks 1 to 5 gave for
Python, so it is no surprise that it behaves like Python. The surprise
is how little it takes. Put the two languages next to each other.

| Python | The small Lisp | In the interpreter |
|---|---|---|
| `x = 3` binds a name in the current frame | `(define x 3)` | `env.define(name, value)` |
| `def f(x): ...` makes a function and binds its name | `(define (f x) ...)` | `eval_define` builds a lambda expression |
| the operands of a call are evaluated before the call | the same | the comprehension in `lisp_eval` |
| `if`, `and`, and `or` are no functions | `if` is a special form | the table `SPECIAL_FORMS` |
| a call makes a frame under the frame in which the function was created | the same | `Frame(function.env)` |
| a function that is returned keeps its frame | the same | the attribute `env` |
| a name is looked up when the body runs, not when the function is defined | the same | `env.lookup` in `lisp_eval` |
| `RecursionError` | `too many nested calls` | Python's recursion carries ours |

Every row was a rule to learn in the first weeks, with a picture or a
box. Now every row is a line of a program that you can read, run, and
change. The Python that you have used all semester is a program of this
kind too. It is much larger, it is written in the language C, and it
has the same parts: a reader that turns a text into a tree, frames that
bind names, and a function that evaluates.

**What shows through.** An interpreter is written in some language, and
where it decides nothing, that language decides.

- The integers of the small Lisp are as large as one likes, and `/`
  returns a number with a point. We wrote no line for either: they are
  Python's numbers and Python's division.
- Frames that nobody can reach any more disappear. We never free a
  frame: Python frees every object that no name and no other object
  refers to.
- The depth of a recursion is limited, because Python's is. A function
  of the small Lisp whose recursive call is a tail call (Week 4) still
  grows the chain of calls, because every `lisp_eval` waits for the
  next one. A Scheme interpreter must not do that. Practice problem 15
  makes ours behave.
- Truth was a place where Python would have decided for us. We
  decided: `is not False` in `eval_if`, and `is_number` in the
  primitives.

**Languages are programs.** A function hides how a computation is done,
and a data type hides how a value is represented. A language is the
third kind of abstraction of this course: a whole way of describing
computations, which an interpreter makes real. Next week looks back at
all three.

> **Lisp connection.** The evaluator of SICP section 4.1 is written in
> Scheme, the language that it evaluates. Such an evaluator is called
> **metacircular**. Its `apply` is our `lisp_apply`, line for line:
>
> ```scheme
> (define (apply procedure arguments)
>   (cond ((primitive-procedure? procedure)
>          (apply-primitive-procedure procedure arguments))
>         ((compound-procedure? procedure)
>          (eval-sequence
>            (procedure-body procedure)
>            (extend-environment
>              (procedure-parameters procedure)
>              arguments
>              (procedure-environment procedure))))
>         (else
>          (error "Unknown procedure type -- APPLY" procedure))))
> ```
>
> `extend-environment` makes the new frame, and `eval-sequence`
> evaluates the body in it. The small Lisp has lists, symbols, `quote`,
> and recursion, so it is rich enough for a first step in this
> direction: the example program `tower.py` holds a calculator that is
> written in the small Lisp, which runs in our interpreter, which runs
> in Python. SICP sums up the idea in one sentence: "The evaluator,
> which determines the meaning of expressions in a programming
> language, is just another program."

---

## Summary

- An **environment** is a chain of **frames**. A frame binds names to
  values and has a parent. `Frame.lookup` looks in the frame and then
  in its parent, up to the global frame.
- `lisp_eval(e, env)` evaluates an expression in an environment: a
  number is its own value, a symbol is looked up, and for a combination
  the operator and the operands are evaluated and the function is
  applied. The operator is an expression like any other.
- A **special form** has an evaluation rule of its own, and the
  evaluator recognises it by its keyword before it evaluates anything.
  `define` binds a name in the first frame, `if` evaluates one of two
  parts, `lambda` makes a function, `quote` returns its operand as
  data, and `begin` evaluates a sequence.
- What counts as true is a decision of the language. In the small Lisp
  every value except `false` is true.
- A function of the user is three things: its **parameters**, its
  **body**, and the **environment** in which it was created.
- `lisp_apply` makes a new frame whose parent is the environment of the
  function, binds the parameters to the arguments in it, and evaluates
  the body there. This is the environment rule of Week 5 as a program.
- `lisp_eval` and `lisp_apply` call each other: the **eval/apply
  cycle**. Recursion and functions that return functions need no code
  of their own.
- A function keeps its environment, so the frame of a call lives on as
  long as a function that was created in it: a **closure**.
- With `quote`, the expressions of the language are data of the
  language: lists and symbols, which `car`, `cdr`, and `cons` take
  apart and build.
- **Lexical scope** looks a name up where the function was created,
  **dynamic scope** where it was called. One line of `lisp_apply`
  decides, and closures need the first.
- An interpreter inherits from the language in which it is written
  whatever it does not decide itself. A language is a program, and its
  rules are decisions.

---

## Self-check: what would Python display?

Predict the display of each numbered item, then open the answers. Each item
starts in a fresh interpreter.

**1.**

```python
class Frame:
    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def lookup(self, name):
        if name in self.bindings:
            return self.bindings[name]
        return self.parent.lookup(name)

g = Frame(None)
g.bindings["n"] = 1
a = Frame(g)
b = Frame(a)
c = Frame(g)
a.bindings["n"] = 2
print(b.lookup("n"), c.lookup("n"), a.parent is c.parent, b.parent is g)
```

**2.**

```python
seen = []

def value(e, env):
    if isinstance(e, str):
        seen.append(e)
        return env[e]
    if not isinstance(e, tuple):
        return e
    if e[0] == "if":
        if value(e[1], env) is not False:
            return value(e[2], env)
        return value(e[3], env)
    return sum([value(part, env) for part in e[1:]])

result = value(("if", "a", ("+", "b", 1), "c"), {"a": 0, "b": 10, "c": 20})
print(result, seen)
```

**3.**

```python
env = {"x": 3}
env["y"] = env["x"] + 1
env["z"] = lambda: env["x"] + 1
env["x"] = 10
print(env["y"], env["z"]())
```

**4.**

```python
def greet():
    return "hello"

table = {"g": greet}

def greet():
    return "goodbye"

print(table["g"](), greet())
```

**5.**

```python
class Scope:
    def __init__(self, bindings, parent):
        self.bindings = bindings
        self.parent = parent

    def lookup(self, name):
        if name in self.bindings:
            return self.bindings[name]
        return self.parent.lookup(name)

def call(parameter, body, scope, argument):
    return body(Scope({parameter: argument}, scope))

top = Scope({"n": 100, "k": 1}, None)
made = Scope({"n": 3}, top)
body = lambda scope: scope.lookup("n") + scope.lookup("k")
print(call("k", body, made, 4), call("k", body, top, 4), call("n", body, top, 4))
```

**6.**

```python
def data(e):
    if not isinstance(e, tuple):
        return e
    if e[0] == "quote":
        return e[1]
    if e[0] == "list":
        return tuple([data(part) for part in e[1:]])
    return sum([data(part) for part in e[1:]])

e = ("list", ("+", 1, 2), ("quote", ("+", 1, 2)), ("quote", "x"))
print(data(e), len(data(e)), data(data(e)[1]))
```

**7.**

```python
n = 100

def show():
    return n

def caller(n):
    return show()

def maker(n):
    return lambda: n

print(caller(5), maker(3)(), [f() for f in [maker(1), maker(2)]])
```

**8.**

```python
values = [0, 1, False, True, (), "false", None]
python_rule = [v for v in values if v]
lisp_rule = [v for v in values if v is not False]
print(len(python_rule), len(lisp_rule), [v for v in lisp_rule if not v])
```

<details>
<summary>Reveal answers</summary>

```python
>>> print(b.lookup("n"), c.lookup("n"), a.parent is c.parent, b.parent is g)
2 1 True False
>>> print(result, seen)
11 ['a', 'b']
>>> print(env["y"], env["z"]())
4 11
>>> print(table["g"](), greet())
hello goodbye
>>> print(call("k", body, made, 4), call("k", body, top, 4), call("n", body, top, 4))
7 104 5
>>> print(data(e), len(data(e)), data(data(e)[1]))
(3, ('+', 1, 2), 'x') 3 3
>>> print(caller(5), maker(3)(), [f() for f in [maker(1), maker(2)]])
100 3 [1, 2]
>>> print(len(python_rule), len(lisp_rule), [v for v in lisp_rule if not v])
3 6 [0, (), None]
```

- Item 1: `b` finds `n` in its parent `a`. `c` hangs under `g` and does
  not see the binding in `a`. The parent of `b` is `a`, not `g`.
- Item 2: 0 is not `False`, so the second part is evaluated. The name
  `c` stands in the part that is not chosen and is never looked up.
- Item 3: `y` is bound to a value, computed while `x` was 3. `z` is
  bound to a function, and its body runs when it is called, when `x` is
  10. That is the difference between `(define y (+ x 1))` and
  `(define (z) (+ x 1))`.
- Item 4: the dictionary holds the function that the name `greet` was
  bound to when the dictionary was made. This is why section 7 needed
  the line `SPECIAL_FORMS["define"] = eval_define`.
- Item 5: the frame of a call hangs under the environment that is
  handed over. Under `made`, `n` is 3 and the argument is `k`. Under
  `top`, `n` is 100. In the last call the parameter is `n` itself, so
  the argument hides the 100, and `k` is found in `top`.
- Item 6: `quote` returns its operand as it is, a tuple or a string.
  The second item of the list is an expression that was not evaluated,
  and the last call evaluates it.
- Item 7: Python has lexical scope. `show` finds the global `n`, and
  each function that `maker` returns keeps the `n` of its own call.
- Item 8: Python counts 0, `False`, the empty tuple, and `None` as
  false. For the rule of the small Lisp only `False` is false, so three
  values are true there that are false for Python.

</details>

---

## Looking ahead

This was the last lecture with new material. Next week looks back over
the whole course: abstraction with functions in Weeks 1 to 5, with data
in Weeks 6 to 13, and with languages in Weeks 14 and 15. It also looks
forward to the course on C and C++, where frames, pairs, and the memory
that Python has managed for us become things that a program must handle
itself. Exam 10, on Weeks 14 and 15, takes place in that week.
