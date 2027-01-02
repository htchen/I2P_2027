# Week 15 Practice — Interpretation of Programs II

18 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_the_value_of_a_name.py
   ```

   No output means that every example passed. Add `-v` to see each example.

The examples are only examples. The online judge runs more tests in four groups: basic inputs, general cases, edge cases, and advanced cases (larger inputs or efficiency).

Three rules hold for every problem, here and in the examinations:

- A function *returns* its result. It prints nothing, unless the problem asks for output.
- The type of a result matters: `4` and `4.0` are different results.
- **Restrictions** are part of the problem. A solution that breaks one receives no credit, even if its results are correct.

## Problems

| # | Problem | Level | Minutes | File |
|---|---------|-------|---------|------|
| 1 | [The Value of a Name](#p01-the-value-of-a-name) | Fundamental | 5 | [`p01_the_value_of_a_name.py`](p01_the_value_of_a_name.py) |
| 2 | [Change a Binding](#p02-change-a-binding) | Fundamental | 10 | [`p02_change_a_binding.py`](p02_change_a_binding.py) |
| 3 | [The Operator Is an Expression](#p03-the-operator-is-an-expression) | Fundamental | 10 | [`p03_the_operator_is_an_expression.py`](p03_the_operator_is_an_expression.py) |
| 4 | [let Is a Call](#p04-let-is-a-call) | Fundamental | 10 | [`p04_let_is_a_call.py`](p04_let_is_a_call.py) |
| 5 | [Fix the Special Forms](#p05-fix-the-special-forms) | Fundamental | 10 | [`p05_fix_the_special_forms.py`](p05_fix_the_special_forms.py) |
| 6 | [Too Few Arguments](#p06-too-few-arguments) | Standard | 15 | [`p06_too_few_arguments.py`](p06_too_few_arguments.py) |
| 7 | [cond Becomes if](#p07-cond-becomes-if) | Standard | 15 | [`p07_cond_becomes_if.py`](p07_cond_becomes_if.py) |
| 8 | [Stop When the Answer Is Known](#p08-stop-when-the-answer-is-known) | Standard | 15 | [`p08_stop_when_the_answer_is_known.py`](p08_stop_when_the_answer_is_known.py) |
| 9 | [Write It in Lisp](#p09-write-it-in-lisp) | Standard | 15 | [`p09_write_it_in_lisp.py`](p09_write_it_in_lisp.py) |
| 10 | [Find and Fix: Whose Names?](#p10-find-and-fix-whose-names) | Standard | 15 | [`p10_find_and_fix_whose_names.py`](p10_find_and_fix_whose_names.py) |
| 11 | [Which Names Are Free?](#p11-which-names-are-free) | Intermediate | 20 | [`p11_which_names_are_free.py`](p11_which_names_are_free.py) |
| 12 | [Derivatives in Lisp](#p12-derivatives-in-lisp) | Intermediate | 25 | [`p12_derivatives_in_lisp.py`](p12_derivatives_in_lisp.py) |
| 13 | [A Function With Dynamic Scope](#p13-a-function-with-dynamic-scope) | Intermediate | 25 | [`p13_a_function_with_dynamic_scope.py`](p13_a_function_with_dynamic_scope.py) |
| 14 | [Assignment and a Loop](#p14-assignment-and-a-loop) | Intermediate | 25 | [`p14_assignment_and_a_loop.py`](p14_assignment_and_a_loop.py) |
| 15 | [Calls That Do Not Wait](#p15-calls-that-do-not-wait) | Challenging | 30 | [`p15_calls_that_do_not_wait.py`](p15_calls_that_do_not_wait.py) |
| 16 | [Forms of Your Own](#p16-forms-of-your-own) | Challenging | 30 | [`p16_forms_of_your_own.py`](p16_forms_of_your_own.py) |
| 17 | [Write the Tests: The Frame of a Call](#p17-write-the-tests-the-frame-of-a-call) | Intermediate | 25 | [`p17_write_the_tests_the_frame_of_a_call.py`](p17_write_the_tests_the_frame_of_a_call.py) |
| 18 | [Read and Rewrite: A Puzzle in Lisp](#p18-read-and-rewrite-a-puzzle-in-lisp) | Intermediate | 25 | [`p18_read_and_rewrite_a_puzzle_in_lisp.py`](p18_read_and_rewrite_a_puzzle_in_lisp.py) |

---

## P01. The Value of a Name

*Fundamental · about 5 minutes · [`p01_the_value_of_a_name.py`](p01_the_value_of_a_name.py)*

The lecture links every frame to its parent. SICP writes an environment
down in another way: as a list of its frames, the frame of the current
call first and the global frame last. Each frame is a dictionary that
binds names to values.

Write `value_of(name, frames)`, which returns the value of the string
`name` in the environment `frames`. The frames are asked in their order,
and the first one that binds the name gives the value: a binding in an
earlier frame hides a binding of the same name in a later one.

If no frame binds the name, the function raises a `NameError` whose
message is `unknown name: ` followed by the name.

The function changes neither the list nor a dictionary in it. A name may
be bound to any value, also to `None`, `0`, or `False`.

```python
def value_of(name, frames):
    """Return the value of name in the list of frames, the nearest frame first.

    >>> frames = [{"x": 4}, {"x": 3, "y": 2}, {"z": 0}]
    >>> value_of("x", frames)
    4
    >>> value_of("y", frames)
    2
    >>> value_of("z", frames)
    0
    >>> value_of("w", frames)
    Traceback (most recent call last):
        ...
    NameError: unknown name: w
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. Change a Binding

*Fundamental · about 10 minutes · [`p02_change_a_binding.py`](p02_change_a_binding.py)*

`define` binds a name in the first frame of an environment. Sometimes a
program wants something else: to change a binding that exists already,
in whichever frame of the chain it is. Python does this with a `nonlocal`
statement (Week 10), and Scheme has the form `set!` for it.

The file gives you the classes `LispError` and `Frame` of the lecture.
Write two functions.

- `frame_of(name, env)` returns the first frame of the environment `env`
  that binds the string `name`: `env` itself, or else its parent, and so
  on. If no frame of the chain binds the name, it returns `None`.
- `assign(name, value, env)` binds `name` to `value` in the frame that
  `frame_of` finds, and returns `None`. No other frame changes. If no
  frame binds the name, the function changes nothing and raises a
  `LispError` whose message is `unknown name: ` followed by the name.

A name may be bound to any value, also to `None`.

```python
class LispError(Exception):
    """A mistake in a program of the small Lisp. (Given.)"""


class Frame:
    """A frame of an environment: bindings of names, and a parent frame. (Given.)"""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins here."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)


def frame_of(name, env):
    """Return the first frame of the environment env that binds name, or None.

    >>> g = Frame(None)
    >>> g.define("total", 0)
    >>> f1 = Frame(g)
    >>> f1.define("k", 5)
    >>> frame_of("total", f1) is g, frame_of("k", f1) is f1
    (True, True)
    >>> print(frame_of("k", g))
    None
    """
    "*** YOUR CODE HERE ***"


def assign(name, value, env):
    """Change the binding of name to value in the frame of env that binds it.

    >>> g = Frame(None)
    >>> g.define("total", 0)
    >>> f1 = Frame(g)
    >>> f1.define("k", 5)
    >>> assign("total", 15, f1)
    >>> g.bindings, f1.bindings
    ({'total': 15}, {'k': 5})
    >>> assign("k", 6, f1)
    >>> f1.lookup("k") + f1.lookup("total")
    21
    """
    "*** YOUR CODE HERE ***"
```

---

## P03. The Operator Is an Expression

*Fundamental · about 10 minutes · [`p03_the_operator_is_an_expression.py`](p03_the_operator_is_an_expression.py)*

In last week's calculator the operator of a combination was a symbol
that was looked up in a table of operators. In a language with names the
operator is an expression like every other part, and it is evaluated in
the same way. So the operator may be a name, and it may also be a
combination whose value is a function.

Write `evaluate(e, env)`, which returns the value of the expression `e`.
Expressions are the nested tuples of the lecture, and `env` is a
dictionary that binds names to values. There are three rules.

1. A number, an `int` or a `float`, is its own value.
2. A string is a name. Its value is `env[e]`.
3. A tuple is a combination. Evaluate all its parts from left to right,
   the first one too. The first value is a function of Python: call it
   with the other values as its arguments, and return what it returns.

The combinations of the tests have at least one part, and every name
that is evaluated is a key of `env`. A function of `env` takes its
arguments one by one, as `lambda a, b: a + b` does. Week 9 has shown how
the items of a list become the arguments of a call:
`function(*arguments)`.

```python
def evaluate(e, env):
    """Return the value of the expression e; the dictionary env binds the names.

    >>> env = {"x": 3, "add": lambda a, b: a + b, "inc": lambda n: n + 1,
    ...        "twice": lambda f: lambda x: f(f(x))}
    >>> evaluate(("add", "x", 4), env)
    7
    >>> evaluate(("add", ("inc", "x"), ("add", 1, 2)), env)
    7
    >>> evaluate((("twice", "inc"), "x"), env)
    5
    >>> evaluate(((("twice", "twice"), "inc"), 0), env)
    4
    """
    "*** YOUR CODE HERE ***"
```

---

## P04. let Is a Call

*Fundamental · about 10 minutes · [`p04_let_is_a_call.py`](p04_let_is_a_call.py)*

Scheme has a form that gives names to values for the length of one
expression:

```text
(let ((x 3) (y 4))
  (+ (* x x) (* y y)))
```

The small Lisp needs no new rule of evaluation for this form, because it
says the same as a call of a `lambda` expression:

```text
((lambda (x y) (+ (* x x) (* y y))) 3 4)
```

The names become the parameters, the body of the `let` becomes the body
of the function, and the expressions for the values become the operands.
A form that is turned into other forms in this way is a derived
expression.

Write `let_to_call(e)`. Its argument is one `let` form as a nested tuple,
`("let", bindings, body)`, in which `bindings` is a tuple of pairs
`(name, expression)`. The function returns the call that says the same,
as a nested tuple.

The function evaluates nothing. It leaves the body and the expressions
of the bindings as they are, also where one of them is a `let` form
itself.

```python
def let_to_call(e):
    """Return the call of a lambda expression that says the same as the let form e.

    >>> body = ("+", ("*", "x", "x"), ("*", "y", "y"))
    >>> let_to_call(("let", (("x", 3), ("y", 4)), body))
    (('lambda', ('x', 'y'), ('+', ('*', 'x', 'x'), ('*', 'y', 'y'))), 3, 4)
    >>> let_to_call(("let", (("n", ("+", 1, 2)),), ("*", "n", "n")))
    (('lambda', ('n',), ('*', 'n', 'n')), ('+', 1, 2))
    >>> let_to_call(("let", (), 5))
    (('lambda', (), 5),)
    """
    "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Special Forms

*Fundamental · about 10 minutes · [`p05_fix_the_special_forms.py`](p05_fix_the_special_forms.py)*

`evaluate(e, env)` is a small evaluator. Expressions are nested tuples,
and `env` is a dictionary that binds names to values; `basic_env()`
returns a new one with the names `true` and `false` and a few primitive
functions, which take the list of their arguments.

A number is its own value, and a name has the value that `env` gives it.
Two kinds of combinations are special forms, and each has a rule of its
own that says which of its parts are evaluated.

- `("define", name, expression)`: the expression is evaluated, the name
  is bound to its value in `env`, and the value of the form is the name.
  The name itself is not evaluated.
- `("if", test, yes, no)`: the test is evaluated. If its value is not
  false, the value of the form is the value of `yes`, and `no` is not
  evaluated. If its value is false, the value of the form is the value
  of `no`, and `yes` is not evaluated. Only `False`, the value of the
  name `false`, is false: the number 0 is not.

For every other combination all parts are evaluated, and the first value
is called with the list of the others.

The function below was written from this description, and it has two
mistakes. Find them and repair them.

```python
def basic_env():
    """Return a new dictionary with true, false, and six primitives. (Given.)"""
    return {
        "true": True,
        "false": False,
        "+": sum,
        "-": lambda numbers: numbers[0] - numbers[1],
        "*": lambda numbers: numbers[0] * numbers[1],
        "/": lambda numbers: numbers[0] / numbers[1],
        "=": lambda numbers: numbers[0] == numbers[1],
        "<": lambda numbers: numbers[0] < numbers[1],
    }


def evaluate(e, env):
    """Return the value of the expression e; the dictionary env binds the names.

    >>> env = basic_env()
    >>> evaluate(("define", "x", ("+", 1, 2)), env)
    'x'
    >>> evaluate(("*", "x", "x"), env)
    9
    >>> evaluate(("if", ("=", "x", 3), ("/", 12, "x"), ("/", 12, 0)), env)
    4.0
    >>> negative, positive = ("define", "sign", -1), ("define", "sign", 1)
    >>> evaluate(("if", ("<", "x", 0), negative, positive), env)
    'sign'
    >>> evaluate("sign", env)
    1
    """
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env[e]
    if e[0] == "define":
        env[e[1]] = e[2]
        return e[1]
    if e[0] == "if":
        test, yes, no = [evaluate(part, env) for part in e[1:]]
        if test is not False:
            return yes
        return no
    function = evaluate(e[0], env)
    return function([evaluate(operand, env) for operand in e[1:]])
```

---

## P06. Too Few Arguments

*Standard · about 15 minutes · [`p06_too_few_arguments.py`](p06_too_few_arguments.py)*

In the lecture a call with the wrong number of arguments is a mistake.
In this problem a call with too few arguments is useful instead. When a
function with the parameters `a b c` is called with one argument, the
result is a function that waits for `b` and `c`. So `(add3 1 2 3)`,
`((add3 1) 2 3)`, `((add3 1 2) 3)`, and `(((add3 1) 2) 3)` all have the
same value. Week 5 called such a function curried. Here every function
of the language is curried, and the place to arrange that is the
function that applies a function.

The file gives you the classes `Frame` and `Function` of the lecture and
a small evaluator, `evaluate(e, env)`, for numbers, names, `define`,
`if`, `lambda`, and calls. For a call it evaluates the operator and the
operands. A primitive is called with the list of the arguments. A
`Function` goes to `apply_function` with that list, and this is the
function that you write.

`apply_function(function, arguments)` works in four steps.

1. If there are more arguments than parameters, it raises a `LispError`
   with the message `too many arguments`.
2. It makes a new frame whose parent is the environment of the function,
   and binds parameters to the arguments in it: the first parameter to
   the first argument, and so on, as far as the arguments go.
3. If every parameter is bound now, it returns the value of the body of
   the function in the new frame.
4. Otherwise it returns a new `Function`. Its parameters are the
   parameters that are not bound yet, its body is the body of the old
   function, and its environment is the new frame.

No frame that existed before the call is changed, and no function.

```python
class LispError(Exception):
    """A mistake in a program of the small Lisp. (Given.)"""


class Frame:
    """A frame of an environment: bindings of names, and a parent frame. (Given.)"""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins here."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)


class Function:
    """A function of the small Lisp: parameters, a body, an environment. (Given.)"""

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env


def evaluate(e, env):
    """Return the value of the expression e in the environment env. (Given.)"""
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env.lookup(e)
    if e[0] == "define":
        target, expression = e[1], e[2]
        if isinstance(target, tuple):
            target, expression = target[0], ("lambda", target[1:], expression)
        env.define(target, evaluate(expression, env))
        return target
    if e[0] == "if":
        if evaluate(e[1], env) is not False:
            return evaluate(e[2], env)
        return evaluate(e[3], env)
    if e[0] == "lambda":
        return Function(e[1], e[2], env)
    function = evaluate(e[0], env)
    arguments = [evaluate(operand, env) for operand in e[1:]]
    if isinstance(function, Function):
        return apply_function(function, arguments)
    return function(arguments)


def global_frame():
    """Return a new global frame with five primitive functions. (Given.)"""
    frame = Frame(None)
    frame.define("+", sum)
    frame.define("-", lambda numbers: numbers[0] - numbers[1])
    frame.define("*", lambda numbers: numbers[0] * numbers[1])
    frame.define("=", lambda numbers: numbers[0] == numbers[1])
    frame.define("<", lambda numbers: numbers[0] < numbers[1])
    return frame


def apply_function(function, arguments):
    """Apply a Function to a list of arguments, which may be too few.

    >>> env = global_frame()
    >>> evaluate(("define", ("add3", "a", "b", "c"), ("+", "a", "b", "c")), env)
    'add3'
    >>> evaluate(("add3", 1, 2, 3), env)
    6
    >>> evaluate((("add3", 1), 2, 3), env)
    6
    >>> evaluate(((("add3", 1), 2), 3), env)
    6
    >>> waiting = evaluate(("add3", 1, 2), env)
    >>> waiting.parameters, waiting.env.bindings
    (('c',), {'a': 1, 'b': 2})
    """
    "*** YOUR CODE HERE ***"
```

---

## P07. cond Becomes if

*Standard · about 15 minutes · [`p07_cond_becomes_if.py`](p07_cond_becomes_if.py)*

The small Lisp has one form for a choice, `if`. A case analysis with
several cases becomes a staircase of `if` forms. Scheme has a form of its
own for this, `cond`, which Week 2 showed beside Python's `elif`:

```text
(cond ((< x 0) (- 0 x))
      ((= x 0) 0)
      (else x))
```

Every clause is a test and an expression. The tests are evaluated in
order, and the value of the form is the value of the expression of the
first clause whose test is not false. The interpreter needs no new rule
of evaluation for this form, because it says the same as

```text
(if (< x 0) (- 0 x) (if (= x 0) 0 x))
```

Write `cond_to_if(e)`, which returns the expression `e` with every `cond`
form replaced by `if` forms. Expressions are nested tuples. A `cond` form
is `("cond", clause, ...)`, and each clause is a tuple
`(test, expression)`.

- A clause whose test is the symbol `else` is the last clause of its
  form. Its expression stands in the place where the last `if` has its
  `no` part.
- If a form has no `else` clause, the symbol `false` stands in that
  place. So the form `(cond)` without clauses becomes `false`.
- A `cond` form may stand anywhere: in a test, in the expression of a
  clause, as an operand, in the body of a `lambda`. All of them are
  replaced.
- One thing is left alone. A `quote` form, `("quote", x)`, is returned
  as it is, whatever `x` holds: that is data and not a program.

Plan before you write: what is the staircase for no clause, and how is
the staircase for some clauses made from the staircase for one clause
less?

```python
# Define your helper functions here.


def cond_to_if(e):
    """Return the expression e with every cond form replaced by if forms.

    >>> cond_to_if(("cond", (("<", "x", 0), ("-", 0, "x")), ("else", "x")))
    ('if', ('<', 'x', 0), ('-', 0, 'x'), 'x')
    >>> cond_to_if(("cond", (("=", "n", 1), 10), (("=", "n", 2), 20)))
    ('if', ('=', 'n', 1), 10, ('if', ('=', 'n', 2), 20, 'false'))
    >>> cond_to_if(("+", 1, ("cond", ("else", 5))))
    ('+', 1, 5)
    >>> cond_to_if(("quote", ("cond", ("else", 5))))
    ('quote', ('cond', ('else', 5)))
    """
    "*** YOUR CODE HERE ***"
```

---

## P08. Stop When the Answer Is Known

*Standard · about 15 minutes · [`p08_stop_when_the_answer_is_known.py`](p08_stop_when_the_answer_is_known.py)*

`not` is a primitive function of the small Lisp: it always needs the
value of its operand. `and` and `or` cannot be primitive functions,
because they stop as soon as the answer is known and leave the rest of
their operands alone. That makes them special forms.

The file gives you a small evaluator, `evaluate(e, env)`. Expressions
are nested tuples, `env` is a dictionary, and `basic_env()` returns a
new one. When the first part of a combination is a key of the dictionary
`SPECIAL_FORMS`, the evaluator hands the whole form and the environment
to the function that stands there. Write the two functions that the last
lines of the file put into that dictionary.

- `eval_and(e, env)` evaluates the form `("and", e1, e2, ...)`. The
  operands are evaluated from left to right. As soon as one of them has
  the value false, the value of the form is false, and the operands
  after it are not evaluated. If none is false, the value of the form is
  the value of the last operand. `(and)` without operands is true.
- `eval_or(e, env)` evaluates the form `("or", e1, e2, ...)`. The
  operands are evaluated from left to right. As soon as one of them has
  a value that is not false, that value is the value of the form, and
  the operands after it are not evaluated. If all are false, the value
  of the form is false. `(or)` without operands is false.

Only `False`, the value of the name `false`, is false. Every other value
counts as true, also 0 and the empty list. No operand is evaluated more
than once.

```python
SPECIAL_FORMS = {}


def evaluate(e, env):
    """Return the value of the expression e; the dictionary env binds the names.
    (Given.)"""
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env[e]
    if e[0] in SPECIAL_FORMS:
        return SPECIAL_FORMS[e[0]](e, env)
    function = evaluate(e[0], env)
    return function([evaluate(operand, env) for operand in e[1:]])


def basic_env():
    """Return a new dictionary with true, false, nil, and five primitives. (Given.)"""
    return {
        "true": True,
        "false": False,
        "nil": (),
        "+": sum,
        "/": lambda numbers: numbers[0] / numbers[1],
        "=": lambda numbers: numbers[0] == numbers[1],
        "<": lambda numbers: numbers[0] < numbers[1],
        "not": lambda values: values[0] is False,
    }


def eval_and(e, env):
    """Return the value of the form e, which is ("and", e1, e2, ...).

    >>> env = basic_env()
    >>> evaluate(("and", ("<", 1, 2), ("<", 2, 3)), env)
    True
    >>> evaluate(("and", ("<", 1, 2), ("+", 3, 4)), env)
    7
    >>> evaluate(("and", ("<", 2, 1), ("/", 1, 0)), env)
    False
    """
    "*** YOUR CODE HERE ***"


def eval_or(e, env):
    """Return the value of the form e, which is ("or", e1, e2, ...).

    >>> env = basic_env()
    >>> evaluate(("or", ("<", 2, 1), ("<", 2, 3)), env)
    True
    >>> evaluate(("or", ("+", 3, 4), ("/", 1, 0)), env)
    7
    >>> evaluate(("or", ("<", 2, 1), ("and", ("<", 1, 2), 0)), env)
    0
    """
    "*** YOUR CODE HERE ***"


SPECIAL_FORMS["and"] = eval_and
SPECIAL_FORMS["or"] = eval_or
```

---

## P09. Write It in Lisp

*Standard · about 15 minutes · [`p09_write_it_in_lisp.py`](p09_write_it_in_lisp.py)*

The interpreter of the lecture is complete, so this problem is solved in
another language. Bind the name `PROGRAM` to a text in the small Lisp
that defines two functions on lists.

- `(nth s k)` returns the item of the list `s` at position `k`.
  Positions are counted from 0, and `k` is an integer from 0 to the
  length of `s` minus 1.
- `(reverse s)` returns the list of the items of `s` in the opposite
  order. Only the list itself is turned around: an item that is a list
  stays as it is.

The program may define more functions than these two, and a definition
may use the others. It is written in the small Lisp alone: with the
special forms `define`, `if`, `lambda`, `quote`, and `begin`, and with
the names of the global frame.

| Names of the global frame | What they are |
|---|---|
| `true`, `false`, `nil` | the two truth values and the empty list |
| `+`, `-`, `*`, `/`, `=`, `<`, `>` | functions of two numbers |
| `not` | true for false, and false for every other value |
| `car`, `cdr`, `cons`, `list`, `null?` | the list functions of the lecture |
| `number?`, `symbol?`, `eq?` | tests: a number, a symbol, the same atom |

The file holds the interpreter, which you can use without reading it,
and at its end the function `ask(question)`: it runs `PROGRAM` in a new
global frame and then evaluates the text `question` there. A function
of the small Lisp cannot call itself more than about a hundred times in
a row, so the lists of the tests have at most 30 items.

```python
PROGRAM = """
(define (nth s k)
  (quote your-code-here))

(define (reverse s)
  (quote your-code-here))
"""


# The interpreter of the lecture, in a short form. Nothing below needs to be changed.


class LispError(Exception):
    """A mistake in a program of the small Lisp. (Given.)"""


def tokenize(text):
    """Return the list of the tokens of the string text. (Given.)"""
    return text.replace("(", " ( ").replace(")", " ) ").split()


def atom(token):
    """Return the number that the token shows, or the token itself. (Given.)"""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take one expression from the front of the list tokens; return it. (Given.)"""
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


def to_lisp(value):
    """Return a value or an expression as a string in the notation of Lisp. (Given.)"""
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, tuple):
        return "(" + " ".join([to_lisp(part) for part in value]) + ")"
    if callable(value):
        return "<primitive>"
    return str(value)


class Frame:
    """A frame of an environment: bindings of names, and a parent frame. (Given.)"""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins here."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)


class Function:
    """A function of the small Lisp: parameters, a body, an environment. (Given.)"""

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env

    def __repr__(self):
        return to_lisp(("lambda", self.parameters, self.body))


def eval_define(e, env):
    """Evaluate (define name expression) or (define (name parameter ...) body).
    (Given.)"""
    target, expression = e[1], e[2]
    if isinstance(target, tuple):
        target, expression = target[0], ("lambda", target[1:], expression)
    env.define(target, lisp_eval(expression, env))
    return target


def eval_if(e, env):
    """Evaluate (if test yes no). Only false is false. (Given.)"""
    if lisp_eval(e[1], env) is not False:
        return lisp_eval(e[2], env)
    return lisp_eval(e[3], env)


def eval_lambda(e, env):
    """Evaluate (lambda (parameter ...) body): make a function. (Given.)"""
    return Function(e[1], e[2], env)


def eval_quote(e, env):
    """Evaluate (quote expression): the value is the expression itself. (Given.)"""
    return e[1]


def eval_begin(e, env):
    """Evaluate (begin expression ...): the value of the last expression. (Given.)"""
    for part in e[1:-1]:
        lisp_eval(part, env)
    return lisp_eval(e[-1], env)


SPECIAL_FORMS = {
    "define": eval_define,
    "if": eval_if,
    "lambda": eval_lambda,
    "quote": eval_quote,
    "begin": eval_begin,
}


def lisp_eval(e, env):
    """Return the value of the expression e in the environment env. (Given.)"""
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env.lookup(e)
    if len(e) == 0:
        raise LispError("() has no operator")
    if e[0] in SPECIAL_FORMS:
        return SPECIAL_FORMS[e[0]](e, env)
    function = lisp_eval(e[0], env)
    arguments = [lisp_eval(operand, env) for operand in e[1:]]
    return lisp_apply(function, arguments)


def lisp_apply(function, arguments):
    """Apply the function to the list of arguments; return the result. (Given.)"""
    if isinstance(function, Function):
        if len(function.parameters) != len(arguments):
            raise LispError("wrong number of arguments")
        frame = Frame(function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    if callable(function):
        return function(arguments)
    raise LispError("not a function: " + to_lisp(function))


def exactly(count, function):
    """Return a primitive that calls function with exactly count arguments. (Given.)"""
    def primitive(arguments):
        if len(arguments) != count:
            raise LispError("wrong number of arguments")
        return function(*arguments)
    return primitive


def car(s):
    """Return the first item of the list s. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("car needs a list that is not empty: " + to_lisp(s))
    return s[0]


def cdr(s):
    """Return the list of the items of s after the first. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("cdr needs a list that is not empty: " + to_lisp(s))
    return s[1:]


def cons(x, s):
    """Return the list that has x in front of the items of the list s. (Given.)"""
    if not isinstance(s, tuple):
        raise LispError("cons needs a list as its second argument: " + to_lisp(s))
    return (x,) + s


def is_number(x):
    """Return True if x is a number of the small Lisp. (Given.)"""
    return isinstance(x, (int, float)) and not isinstance(x, bool)


BUILT_IN = {
    "true": True,
    "false": False,
    "nil": (),
    "+": exactly(2, lambda a, b: a + b),
    "-": exactly(2, lambda a, b: a - b),
    "*": exactly(2, lambda a, b: a * b),
    "/": exactly(2, lambda a, b: a / b),
    "=": exactly(2, lambda a, b: a == b),
    "<": exactly(2, lambda a, b: a < b),
    ">": exactly(2, lambda a, b: a > b),
    "not": exactly(1, lambda x: x is False),
    "car": exactly(1, car),
    "cdr": exactly(1, cdr),
    "cons": exactly(2, cons),
    "list": tuple,
    "null?": exactly(1, lambda s: s == ()),
    "number?": exactly(1, is_number),
    "symbol?": exactly(1, lambda x: isinstance(x, str)),
    "eq?": exactly(2, lambda a, b: type(a) == type(b) and a == b),
}


def global_frame():
    """Return a new global frame that binds the names of BUILT_IN. (Given.)"""
    frame = Frame(None)
    for name in BUILT_IN:
        frame.define(name, BUILT_IN[name])
    return frame


def run(program, env):
    """Evaluate every expression of the text program in env, and return the last
    value. (Given.)"""
    tokens = tokenize(program)
    value = None
    while len(tokens) > 0:
        value = lisp_eval(read_from(tokens), env)
    return value


def ask(question):
    """Run PROGRAM in a new global frame, and return the value of the text question
    there, in the notation of Lisp. (Given.)

    >>> ask("(nth (quote (a b c)) 1)")
    'b'
    >>> ask("(nth (list 10 20 (+ 10 20)) 2)")
    '30'
    >>> ask("(reverse (quote (1 2 3)))")
    '(3 2 1)'
    >>> ask("(reverse (quote ((a b) c (d (e f)))))")
    '((d (e f)) c (a b))'
    """
    env = global_frame()
    run(PROGRAM, env)
    return to_lisp(run(question, env))
```

---

## P10. Find and Fix: Whose Names?

*Standard · about 15 minutes · [`p10_find_and_fix_whose_names.py`](p10_find_and_fix_whose_names.py)*

A very small language has numbers, names, sums, and functions of one
parameter. Its expressions are nested tuples.

| Expression | Meaning |
|---|---|
| a number | itself |
| a string | a name, with the value that the environment gives it |
| `("+", a, b)` | the sum of the values of `a` and `b` |
| `("fn", name, body)` | a function with the parameter `name` |
| `(f, a)` | a call: the value of `f` is applied to the value of `a` |

An environment is a dictionary. The value of a `fn` form is the tuple
`("function", name, body, env)`, in which `env` is the dictionary in
which the form was evaluated. A call makes a new dictionary and evaluates
the body of the function in it. The rule of the language is the rule of
the lecture: the new dictionary has the bindings of the dictionary *of
the function*, and one more, the parameter bound to the argument. No
dictionary is ever changed after it was made, so a copy does the work of
a frame with a parent.

`value(e, env)` is supposed to return the value of `e` in `env`.

```python
def value(e, env):
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env[e]
    if e[0] == "+":
        return value(e[1], env) + value(e[2], env)
    if e[0] == "fn":
        return ("function", e[1], e[2], env)
    function = value(e[0], env)
    argument = value(e[1], env)
    frame = dict(env)
    frame[function[1]] = argument
    return value(function[2], frame)
```

The function has a bug. Do two things.

1. Bind the name `counterexample` to an expression of the language whose
   value in the empty environment is a number, and for which
   `value(counterexample, {})` does not return that number: it returns
   another one, or it stops with an exception. Written as a nested
   tuple, the expression has at most 50 strings and numbers. For many
   expressions the function is right, so choose with care.
2. Write `fixed_value(e, env)`, which returns the right value of every
   expression of the language in every environment.

**Restrictions**

- Do not import anything.

```python
counterexample = (("fn", "x", ("+", "x", 1)), 2)


def fixed_value(e, env):
    """Return the value of the expression e in the dictionary env.

    >>> fixed_value(("+", "n", 1), {"n": 4})
    5
    >>> fixed_value((("fn", "x", ("+", "x", "x")), 21), {})
    42
    >>> fixed_value((("fn", "f", ("f", ("f", 5))), ("fn", "n", ("+", "n", 1))), {})
    7
    >>> fixed_value(("fn", "x", ("+", "x", "k")), {"k": 1})
    ('function', 'x', ('+', 'x', 'k'), {'k': 1})
    """
    "*** YOUR CODE HERE ***"
```

---

## P11. Which Names Are Free?

*Intermediate · about 20 minutes · [`p11_which_names_are_free.py`](p11_which_names_are_free.py)*

Under lexical scope the names in the body of a function are of two
kinds. A parameter gets its value from the call. Every other name is
*free* in the function: its value comes from the environment in which
the function was made. Which names are free can be read from the text of
a program, without running it, and that is why a program with lexical
scope can be understood by reading it.

Write `free_names(e)`, which returns the sorted list of the names that
occur free in the expression `e` of the small Lisp, each name once.
Expressions are nested tuples, and these are the rules.

- A number has no names.
- A symbol, which is a string, is a name, and it occurs free.
- `("quote", x)` has no names: `x` is data.
- `("lambda", parameters, body)` has the names that occur free in the
  body, without the parameters.
- `("if", test, yes, no)` has the names that occur free in one of its
  three parts. The word `if` is not a name.
- Every other tuple is a call. It has the names that occur free in one
  of its parts. The operator is a part like the others, so `+` and `car`
  are names. The empty tuple has no names.

A name can be a parameter in one place of an expression and free in
another: in `((lambda (x) x) x)` the last `x` occurs free.

Plan before you write: a helper function that returns a set makes the
rules short.

```python
# Define your helper functions here.


def free_names(e):
    """Return the sorted list of the names that occur free in the expression e.

    >>> free_names(("+", "x", ("*", "y", 2)))
    ['*', '+', 'x', 'y']
    >>> free_names(("lambda", ("x",), ("+", "x", "y")))
    ['+', 'y']
    >>> free_names(("lambda", ("n",), ("lambda", ("k",), ("+", "n", "k"))))
    ['+']
    >>> free_names((("lambda", ("x",), "x"), "x"))
    ['x']
    >>> free_names(("if", ("null?", "s"), ("quote", ("a", "b")), ("car", "s")))
    ['car', 'null?', 's']
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. Derivatives in Lisp

*Intermediate · about 25 minutes · [`p12_derivatives_in_lisp.py`](p12_derivatives_in_lisp.py)*

In Week 9 a Python program took the derivative of an expression that was
a nested tuple. Such an expression is a list of the small Lisp, and a
`quote` hands it to a program as data. So the program of Week 9 can be
written in the language whose expressions it works on.

Bind the name `PROGRAM` to a text in the small Lisp that defines
`(deriv e x)`: the derivative of the expression `e` with respect to the
symbol `x`. An expression is a number, a symbol, a sum `(+ a b)`, or a
product `(* a b)`; sums and products have exactly two operands. These
are the rules, in which `da` and `db` stand for the derivatives of `a`
and `b`.

| `e` | `(deriv e x)` |
|---|---|
| a number | `0` |
| the symbol `x` | `1` |
| another symbol | `0` |
| `(+ a b)` | `(+ da db)` |
| `(* a b)` | `(+ (* a db) (* da b))` |

The result is not simplified: the program builds exactly the lists of
the table, so the derivative of `(* x x)` with respect to `x` is
`(+ (* x 1) (* 1 x))`.

The program may define more functions than `deriv`, and you will want
some: Week 9 used selectors and constructors, and they are as useful
here. It is written in the small Lisp alone: with the special forms
`define`, `if`, `lambda`, `quote`, and `begin`, and with the names of the
global frame.

| Names of the global frame | What they are |
|---|---|
| `true`, `false`, `nil` | the two truth values and the empty list |
| `+`, `-`, `*`, `/`, `=`, `<`, `>` | functions of two numbers |
| `not` | true for false, and false for every other value |
| `car`, `cdr`, `cons`, `list`, `null?` | the list functions of the lecture |
| `number?`, `symbol?` | tests for the kind of a value |
| `eq?` | true for the same symbol or the same number |

The file holds the interpreter, which you can use without reading it,
and at its end the function `ask(question)`: it runs `PROGRAM` in a new
global frame and then evaluates the text `question` there.

```python
PROGRAM = """
(define (deriv e x)
  (quote your-code-here))
"""


# The interpreter of the lecture, in a short form. Nothing below needs to be changed.


class LispError(Exception):
    """A mistake in a program of the small Lisp. (Given.)"""


def tokenize(text):
    """Return the list of the tokens of the string text. (Given.)"""
    return text.replace("(", " ( ").replace(")", " ) ").split()


def atom(token):
    """Return the number that the token shows, or the token itself. (Given.)"""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take one expression from the front of the list tokens; return it. (Given.)"""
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


def to_lisp(value):
    """Return a value or an expression as a string in the notation of Lisp. (Given.)"""
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, tuple):
        return "(" + " ".join([to_lisp(part) for part in value]) + ")"
    if callable(value):
        return "<primitive>"
    return str(value)


class Frame:
    """A frame of an environment: bindings of names, and a parent frame. (Given.)"""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins here."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)


class Function:
    """A function of the small Lisp: parameters, a body, an environment. (Given.)"""

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env

    def __repr__(self):
        return to_lisp(("lambda", self.parameters, self.body))


def eval_define(e, env):
    """Evaluate (define name expression) or (define (name parameter ...) body).
    (Given.)"""
    target, expression = e[1], e[2]
    if isinstance(target, tuple):
        target, expression = target[0], ("lambda", target[1:], expression)
    env.define(target, lisp_eval(expression, env))
    return target


def eval_if(e, env):
    """Evaluate (if test yes no). Only false is false. (Given.)"""
    if lisp_eval(e[1], env) is not False:
        return lisp_eval(e[2], env)
    return lisp_eval(e[3], env)


def eval_lambda(e, env):
    """Evaluate (lambda (parameter ...) body): make a function. (Given.)"""
    return Function(e[1], e[2], env)


def eval_quote(e, env):
    """Evaluate (quote expression): the value is the expression itself. (Given.)"""
    return e[1]


def eval_begin(e, env):
    """Evaluate (begin expression ...): the value of the last expression. (Given.)"""
    for part in e[1:-1]:
        lisp_eval(part, env)
    return lisp_eval(e[-1], env)


SPECIAL_FORMS = {
    "define": eval_define,
    "if": eval_if,
    "lambda": eval_lambda,
    "quote": eval_quote,
    "begin": eval_begin,
}


def lisp_eval(e, env):
    """Return the value of the expression e in the environment env. (Given.)"""
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env.lookup(e)
    if len(e) == 0:
        raise LispError("() has no operator")
    if e[0] in SPECIAL_FORMS:
        return SPECIAL_FORMS[e[0]](e, env)
    function = lisp_eval(e[0], env)
    arguments = [lisp_eval(operand, env) for operand in e[1:]]
    return lisp_apply(function, arguments)


def lisp_apply(function, arguments):
    """Apply the function to the list of arguments; return the result. (Given.)"""
    if isinstance(function, Function):
        if len(function.parameters) != len(arguments):
            raise LispError("wrong number of arguments")
        frame = Frame(function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    if callable(function):
        return function(arguments)
    raise LispError("not a function: " + to_lisp(function))


def exactly(count, function):
    """Return a primitive that calls function with exactly count arguments. (Given.)"""
    def primitive(arguments):
        if len(arguments) != count:
            raise LispError("wrong number of arguments")
        return function(*arguments)
    return primitive


def car(s):
    """Return the first item of the list s. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("car needs a list that is not empty: " + to_lisp(s))
    return s[0]


def cdr(s):
    """Return the list of the items of s after the first. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("cdr needs a list that is not empty: " + to_lisp(s))
    return s[1:]


def cons(x, s):
    """Return the list that has x in front of the items of the list s. (Given.)"""
    if not isinstance(s, tuple):
        raise LispError("cons needs a list as its second argument: " + to_lisp(s))
    return (x,) + s


def is_number(x):
    """Return True if x is a number of the small Lisp. (Given.)"""
    return isinstance(x, (int, float)) and not isinstance(x, bool)


BUILT_IN = {
    "true": True,
    "false": False,
    "nil": (),
    "+": exactly(2, lambda a, b: a + b),
    "-": exactly(2, lambda a, b: a - b),
    "*": exactly(2, lambda a, b: a * b),
    "/": exactly(2, lambda a, b: a / b),
    "=": exactly(2, lambda a, b: a == b),
    "<": exactly(2, lambda a, b: a < b),
    ">": exactly(2, lambda a, b: a > b),
    "not": exactly(1, lambda x: x is False),
    "car": exactly(1, car),
    "cdr": exactly(1, cdr),
    "cons": exactly(2, cons),
    "list": tuple,
    "null?": exactly(1, lambda s: s == ()),
    "number?": exactly(1, is_number),
    "symbol?": exactly(1, lambda x: isinstance(x, str)),
    "eq?": exactly(2, lambda a, b: type(a) == type(b) and a == b),
}


def global_frame():
    """Return a new global frame that binds the names of BUILT_IN. (Given.)"""
    frame = Frame(None)
    for name in BUILT_IN:
        frame.define(name, BUILT_IN[name])
    return frame


def run(program, env):
    """Evaluate every expression of the text program in env, and return the last
    value. (Given.)"""
    tokens = tokenize(program)
    value = None
    while len(tokens) > 0:
        value = lisp_eval(read_from(tokens), env)
    return value


def ask(question):
    """Run PROGRAM in a new global frame, and return the value of the text question
    there, in the notation of Lisp. (Given.)

    >>> ask("(deriv (quote (+ x 3)) (quote x))")
    '(+ 1 0)'
    >>> ask("(deriv (quote (* x y)) (quote x))")
    '(+ (* x 0) (* 1 y))'
    >>> ask("(deriv (quote (* x y)) (quote y))")
    '(+ (* x 1) (* 0 y))'
    >>> ask("(deriv (quote (* (+ x 1) x)) (quote x))")
    '(+ (* (+ x 1) 1) (* (+ 1 0) x))'
    """
    env = global_frame()
    run(PROGRAM, env)
    return to_lisp(run(question, env))
```

---

## P13. A Function With Dynamic Scope

*Intermediate · about 25 minutes · [`p13_a_function_with_dynamic_scope.py`](p13_a_function_with_dynamic_scope.py)*

The lecture changed one line of `lisp_apply` and every function of the
small Lisp had dynamic scope. A language can also have both kinds of
functions side by side. Early Lisp systems did, and this problem adds
the second kind: a function that is made by the special form `mu`.

```text
(define n 100)
(define show (mu () n))
(define (caller n) (show))
(caller 5)
```

`(lambda () n)` in the second line would make `(caller 5)` return 100,
the `n` of the place where the function was made. With `mu` the answer
is 5, the `n` of the caller.

- `(mu (parameter ...) body)` makes a function that has parameters and
  a body, and no environment of its own.
- When such a function is applied, the new frame of the call hangs
  under the frame *of the call*: the environment in which the call
  expression was evaluated. The parameters are bound in the new frame
  and the body is evaluated there, as for every function. A wrong number
  of arguments is the same mistake as for a `lambda` function.

The file holds the interpreter of the lecture in a short form: the
special forms do not check how they are written, and `+`, `-`, `*`, and
`/` take exactly two numbers. It has one change: `lisp_eval` hands the
environment of the call to `lisp_apply` as a third argument, `env`, and
`lisp_apply` does not use it yet. Do three things.

1. Write the class `Mu`. An object is made with `Mu(parameters, body)`
   and has these two attributes. It is displayed like the form that made
   it, for example `(mu (k) (+ n k))`; look at the class `Function`.
2. Write `eval_mu(e, env)`, which evaluates a `mu` form. The last line
   of the file puts it into the table `SPECIAL_FORMS`.
3. Change `lisp_apply` so that it applies a `Mu` as described. A
   `Function` and a primitive are applied as before.

```python
class LispError(Exception):
    """A mistake in a program of the small Lisp. (Given.)"""


def tokenize(text):
    """Return the list of the tokens of the string text. (Given.)"""
    return text.replace("(", " ( ").replace(")", " ) ").split()


def atom(token):
    """Return the number that the token shows, or the token itself. (Given.)"""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take one expression from the front of the list tokens; return it. (Given.)"""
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


def to_lisp(value):
    """Return a value or an expression as a string in the notation of Lisp. (Given.)"""
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, tuple):
        return "(" + " ".join([to_lisp(part) for part in value]) + ")"
    if callable(value):
        return "<primitive>"
    return str(value)


class Frame:
    """A frame of an environment: bindings of names, and a parent frame. (Given.)"""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins here."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)


class Function:
    """A function of the small Lisp: parameters, a body, an environment. (Given.)"""

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env

    def __repr__(self):
        return to_lisp(("lambda", self.parameters, self.body))


def eval_define(e, env):
    """Evaluate (define name expression) or (define (name parameter ...) body).
    (Given.)"""
    target, expression = e[1], e[2]
    if isinstance(target, tuple):
        target, expression = target[0], ("lambda", target[1:], expression)
    env.define(target, lisp_eval(expression, env))
    return target


def eval_if(e, env):
    """Evaluate (if test yes no). Only false is false. (Given.)"""
    if lisp_eval(e[1], env) is not False:
        return lisp_eval(e[2], env)
    return lisp_eval(e[3], env)


def eval_lambda(e, env):
    """Evaluate (lambda (parameter ...) body): make a function. (Given.)"""
    return Function(e[1], e[2], env)


def eval_quote(e, env):
    """Evaluate (quote expression): the value is the expression itself. (Given.)"""
    return e[1]


def eval_begin(e, env):
    """Evaluate (begin expression ...): the value of the last expression. (Given.)"""
    for part in e[1:-1]:
        lisp_eval(part, env)
    return lisp_eval(e[-1], env)


SPECIAL_FORMS = {
    "define": eval_define,
    "if": eval_if,
    "lambda": eval_lambda,
    "quote": eval_quote,
    "begin": eval_begin,
}


def lisp_eval(e, env):
    """Return the value of the expression e in the environment env. (Given.)"""
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env.lookup(e)
    if len(e) == 0:
        raise LispError("() has no operator")
    if e[0] in SPECIAL_FORMS:
        return SPECIAL_FORMS[e[0]](e, env)
    function = lisp_eval(e[0], env)
    arguments = [lisp_eval(operand, env) for operand in e[1:]]
    return lisp_apply(function, arguments, env)


def lisp_apply(function, arguments, env):
    """Apply the function to the arguments; env is the environment of the call."""
    if isinstance(function, Function):
        if len(function.parameters) != len(arguments):
            raise LispError("wrong number of arguments")
        frame = Frame(function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    if callable(function):
        return function(arguments)
    raise LispError("not a function: " + to_lisp(function))


def exactly(count, function):
    """Return a primitive that calls function with exactly count arguments. (Given.)"""
    def primitive(arguments):
        if len(arguments) != count:
            raise LispError("wrong number of arguments")
        return function(*arguments)
    return primitive


def car(s):
    """Return the first item of the list s. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("car needs a list that is not empty: " + to_lisp(s))
    return s[0]


def cdr(s):
    """Return the list of the items of s after the first. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("cdr needs a list that is not empty: " + to_lisp(s))
    return s[1:]


def cons(x, s):
    """Return the list that has x in front of the items of the list s. (Given.)"""
    if not isinstance(s, tuple):
        raise LispError("cons needs a list as its second argument: " + to_lisp(s))
    return (x,) + s


def is_number(x):
    """Return True if x is a number of the small Lisp. (Given.)"""
    return isinstance(x, (int, float)) and not isinstance(x, bool)


BUILT_IN = {
    "true": True,
    "false": False,
    "nil": (),
    "+": exactly(2, lambda a, b: a + b),
    "-": exactly(2, lambda a, b: a - b),
    "*": exactly(2, lambda a, b: a * b),
    "/": exactly(2, lambda a, b: a / b),
    "=": exactly(2, lambda a, b: a == b),
    "<": exactly(2, lambda a, b: a < b),
    ">": exactly(2, lambda a, b: a > b),
    "not": exactly(1, lambda x: x is False),
    "car": exactly(1, car),
    "cdr": exactly(1, cdr),
    "cons": exactly(2, cons),
    "list": tuple,
    "null?": exactly(1, lambda s: s == ()),
    "number?": exactly(1, is_number),
    "symbol?": exactly(1, lambda x: isinstance(x, str)),
    "eq?": exactly(2, lambda a, b: type(a) == type(b) and a == b),
}


def global_frame():
    """Return a new global frame that binds the names of BUILT_IN. (Given.)"""
    frame = Frame(None)
    for name in BUILT_IN:
        frame.define(name, BUILT_IN[name])
    return frame


def run(program, env):
    """Evaluate every expression of the text program in env, and return the last
    value. (Given.)"""
    tokens = tokenize(program)
    value = None
    while len(tokens) > 0:
        value = lisp_eval(read_from(tokens), env)
    return value


class Mu:
    """A function with dynamic scope: parameters and a body, and no environment.

    >>> Mu(("k",), ("+", "n", "k"))
    (mu (k) (+ n k))
    """

    def __init__(self, parameters, body):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"


def eval_mu(e, env):
    """Evaluate (mu (parameter ...) body): make a function with dynamic scope.

    >>> env = global_frame()
    >>> run("(define n 100)  (define show (mu () n))  (define (caller n) (show))", env)
    'caller'
    >>> run("(caller 5)", env)
    5
    >>> run("(show)", env)
    100
    >>> run("(define add-n (mu (k) (+ n k)))  (define (f n) (add-n 1))  (f 10)", env)
    11
    """
    "*** YOUR CODE HERE ***"


SPECIAL_FORMS["mu"] = eval_mu
```

---

## P14. Assignment and a Loop

*Intermediate · about 25 minutes · [`p14_assignment_and_a_loop.py`](p14_assignment_and_a_loop.py)*

The small Lisp of the lecture has no assignment and no loop: a name is
bound once, and whatever repeats is a recursion. This problem adds both,
as two special forms. With them the language can hold state, as Python
does since Week 10.

The file holds the interpreter of the lecture in a short form: the
special forms do not check how they are written, and `+`, `-`, `*`, and
`/` take exactly two numbers. Write the two functions that its last
lines put into the table `SPECIAL_FORMS`.

- `eval_set(e, env)` evaluates the form `(set! name expression)`. First
  it evaluates the expression in `env`. Then it looks for the first
  frame of the environment that binds the name: `env` itself, or else
  its parent, and so on. It binds the name to the value in that frame.
  The value of the form is the new value of the name. If no frame binds
  the name, the form changes nothing and raises a `LispError` whose
  message is `unknown name: ` followed by the name.
- `eval_while(e, env)` evaluates the form `(while test body)`. It
  evaluates the test in `env`. If the value is not false, it evaluates
  the body in `env`, and starts again with the test. When the value of
  the test is false, the form ends, and its value is false. Only `False`
  is false, as everywhere in the small Lisp.

A `while` form may make thousands of passes. It must not make Python's
chain of calls longer with every pass.

```python
class LispError(Exception):
    """A mistake in a program of the small Lisp. (Given.)"""


def tokenize(text):
    """Return the list of the tokens of the string text. (Given.)"""
    return text.replace("(", " ( ").replace(")", " ) ").split()


def atom(token):
    """Return the number that the token shows, or the token itself. (Given.)"""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take one expression from the front of the list tokens; return it. (Given.)"""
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


def to_lisp(value):
    """Return a value or an expression as a string in the notation of Lisp. (Given.)"""
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, tuple):
        return "(" + " ".join([to_lisp(part) for part in value]) + ")"
    if callable(value):
        return "<primitive>"
    return str(value)


class Frame:
    """A frame of an environment: bindings of names, and a parent frame. (Given.)"""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins here."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)


class Function:
    """A function of the small Lisp: parameters, a body, an environment. (Given.)"""

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env

    def __repr__(self):
        return to_lisp(("lambda", self.parameters, self.body))


def eval_define(e, env):
    """Evaluate (define name expression) or (define (name parameter ...) body).
    (Given.)"""
    target, expression = e[1], e[2]
    if isinstance(target, tuple):
        target, expression = target[0], ("lambda", target[1:], expression)
    env.define(target, lisp_eval(expression, env))
    return target


def eval_if(e, env):
    """Evaluate (if test yes no). Only false is false. (Given.)"""
    if lisp_eval(e[1], env) is not False:
        return lisp_eval(e[2], env)
    return lisp_eval(e[3], env)


def eval_lambda(e, env):
    """Evaluate (lambda (parameter ...) body): make a function. (Given.)"""
    return Function(e[1], e[2], env)


def eval_quote(e, env):
    """Evaluate (quote expression): the value is the expression itself. (Given.)"""
    return e[1]


def eval_begin(e, env):
    """Evaluate (begin expression ...): the value of the last expression. (Given.)"""
    for part in e[1:-1]:
        lisp_eval(part, env)
    return lisp_eval(e[-1], env)


SPECIAL_FORMS = {
    "define": eval_define,
    "if": eval_if,
    "lambda": eval_lambda,
    "quote": eval_quote,
    "begin": eval_begin,
}


def lisp_eval(e, env):
    """Return the value of the expression e in the environment env. (Given.)"""
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env.lookup(e)
    if len(e) == 0:
        raise LispError("() has no operator")
    if e[0] in SPECIAL_FORMS:
        return SPECIAL_FORMS[e[0]](e, env)
    function = lisp_eval(e[0], env)
    arguments = [lisp_eval(operand, env) for operand in e[1:]]
    return lisp_apply(function, arguments)


def lisp_apply(function, arguments):
    """Apply the function to the list of arguments; return the result. (Given.)"""
    if isinstance(function, Function):
        if len(function.parameters) != len(arguments):
            raise LispError("wrong number of arguments")
        frame = Frame(function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    if callable(function):
        return function(arguments)
    raise LispError("not a function: " + to_lisp(function))


def exactly(count, function):
    """Return a primitive that calls function with exactly count arguments. (Given.)"""
    def primitive(arguments):
        if len(arguments) != count:
            raise LispError("wrong number of arguments")
        return function(*arguments)
    return primitive


def car(s):
    """Return the first item of the list s. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("car needs a list that is not empty: " + to_lisp(s))
    return s[0]


def cdr(s):
    """Return the list of the items of s after the first. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("cdr needs a list that is not empty: " + to_lisp(s))
    return s[1:]


def cons(x, s):
    """Return the list that has x in front of the items of the list s. (Given.)"""
    if not isinstance(s, tuple):
        raise LispError("cons needs a list as its second argument: " + to_lisp(s))
    return (x,) + s


def is_number(x):
    """Return True if x is a number of the small Lisp. (Given.)"""
    return isinstance(x, (int, float)) and not isinstance(x, bool)


BUILT_IN = {
    "true": True,
    "false": False,
    "nil": (),
    "+": exactly(2, lambda a, b: a + b),
    "-": exactly(2, lambda a, b: a - b),
    "*": exactly(2, lambda a, b: a * b),
    "/": exactly(2, lambda a, b: a / b),
    "=": exactly(2, lambda a, b: a == b),
    "<": exactly(2, lambda a, b: a < b),
    ">": exactly(2, lambda a, b: a > b),
    "not": exactly(1, lambda x: x is False),
    "car": exactly(1, car),
    "cdr": exactly(1, cdr),
    "cons": exactly(2, cons),
    "list": tuple,
    "null?": exactly(1, lambda s: s == ()),
    "number?": exactly(1, is_number),
    "symbol?": exactly(1, lambda x: isinstance(x, str)),
    "eq?": exactly(2, lambda a, b: type(a) == type(b) and a == b),
}


def global_frame():
    """Return a new global frame that binds the names of BUILT_IN. (Given.)"""
    frame = Frame(None)
    for name in BUILT_IN:
        frame.define(name, BUILT_IN[name])
    return frame


def run(program, env):
    """Evaluate every expression of the text program in env, and return the last
    value. (Given.)"""
    tokens = tokenize(program)
    value = None
    while len(tokens) > 0:
        value = lisp_eval(read_from(tokens), env)
    return value


def eval_set(e, env):
    """Evaluate (set! name expression): change the binding of the name.

    >>> env = global_frame()
    >>> run("(define total 10)  (set! total (+ total 5))", env)
    15
    >>> run("(define (add! n) (set! total (+ total n)))  (add! 7)  total", env)
    22
    """
    "*** YOUR CODE HERE ***"


def eval_while(e, env):
    """Evaluate (while test body): repeat the body as long as the test is not false.

    >>> env = global_frame()
    >>> program = '''
    ... (define (sum-to n)
    ...   (begin (define total 0)
    ...          (define k 1)
    ...          (while (< k (+ n 1))
    ...            (begin (set! total (+ total k))
    ...                   (set! k (+ k 1))))
    ...          total))
    ... '''
    >>> run(program, env)
    'sum-to'
    >>> run("(sum-to 100)", env)
    5050
    >>> run("(while false 1)", env)
    False
    """
    "*** YOUR CODE HERE ***"


SPECIAL_FORMS["set!"] = eval_set
SPECIAL_FORMS["while"] = eval_while
```

---

## P15. Calls That Do Not Wait

*Challenging · about 30 minutes · [`p15_calls_that_do_not_wait.py`](p15_calls_that_do_not_wait.py)*

```text
(define (count n)
  (if (= n 0) (quote done) (count (- n 1))))
```

This function is a loop that is written as a recursion. The call
`(count (- n 1))` is the last thing that the body does, so nothing waits
for its value: Week 4 called it a tail call. The interpreter of the
lecture lets something wait all the same. `lisp_eval` calls
`lisp_apply`, which calls `lisp_eval` for the body, which calls
`eval_if`, which calls `lisp_eval` for the branch, and every one of
these calls of Python waits for the next. `(count 300)` ends with a
`RecursionError`.

Scheme promises that a tail call takes no room, and this problem makes
the small Lisp keep that promise. Change `lisp_eval` so that an
expression in *tail position* is not handed to a new call of
`lisp_eval`. It takes the place of the expression that the running call
works on. Three expressions are in tail position:

- the branch of an `if` form that the test chooses;
- the last expression of a `begin` form;
- the body of a function of the user that is applied. It is evaluated
  in the new frame of the call.

For these, bind `e` and `env` to the new expression and to its
environment, and go round a loop, `while True:`. Everything else is
evaluated as before: the test of an `if` form, the earlier expressions
of a `begin` form, the operator and the operands of a call, the other
special forms, and the primitive functions.

The file holds the interpreter of the lecture in a short form: the
special forms do not check how they are written, and `+`, `-`, `*`, and
`/` take exactly two numbers.

The values of all programs stay the same, and so do the mistakes that
are reported. What changes is how long a program may run: one whose
repeated calls are all tail calls is a loop now.

You may change other functions of the file as well.

**Restrictions**

- Do not import anything.

```python
class LispError(Exception):
    """A mistake in a program of the small Lisp. (Given.)"""


def tokenize(text):
    """Return the list of the tokens of the string text. (Given.)"""
    return text.replace("(", " ( ").replace(")", " ) ").split()


def atom(token):
    """Return the number that the token shows, or the token itself. (Given.)"""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take one expression from the front of the list tokens; return it. (Given.)"""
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


def to_lisp(value):
    """Return a value or an expression as a string in the notation of Lisp. (Given.)"""
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, tuple):
        return "(" + " ".join([to_lisp(part) for part in value]) + ")"
    if callable(value):
        return "<primitive>"
    return str(value)


class Frame:
    """A frame of an environment: bindings of names, and a parent frame. (Given.)"""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins here."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)


class Function:
    """A function of the small Lisp: parameters, a body, an environment. (Given.)"""

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env

    def __repr__(self):
        return to_lisp(("lambda", self.parameters, self.body))


def eval_define(e, env):
    """Evaluate (define name expression) or (define (name parameter ...) body).
    (Given.)"""
    target, expression = e[1], e[2]
    if isinstance(target, tuple):
        target, expression = target[0], ("lambda", target[1:], expression)
    env.define(target, lisp_eval(expression, env))
    return target


def eval_if(e, env):
    """Evaluate (if test yes no). Only false is false. (Given.)"""
    if lisp_eval(e[1], env) is not False:
        return lisp_eval(e[2], env)
    return lisp_eval(e[3], env)


def eval_lambda(e, env):
    """Evaluate (lambda (parameter ...) body): make a function. (Given.)"""
    return Function(e[1], e[2], env)


def eval_quote(e, env):
    """Evaluate (quote expression): the value is the expression itself. (Given.)"""
    return e[1]


def eval_begin(e, env):
    """Evaluate (begin expression ...): the value of the last expression. (Given.)"""
    for part in e[1:-1]:
        lisp_eval(part, env)
    return lisp_eval(e[-1], env)


SPECIAL_FORMS = {
    "define": eval_define,
    "if": eval_if,
    "lambda": eval_lambda,
    "quote": eval_quote,
    "begin": eval_begin,
}


def lisp_eval(e, env):
    """Return the value of the expression e in the environment env.

    >>> env = global_frame()
    >>> run("(define (count n) (if (= n 0) (quote done) (count (- n 1))))", env)
    'count'
    >>> run("(count 2000)", env)
    'done'
    >>> program = '''
    ... (define (sum-to n total)
    ...   (if (= n 0) total (sum-to (- n 1) (+ total n))))
    ... '''
    >>> run(program, env)
    'sum-to'
    >>> run("(sum-to 2000 0)", env)
    2001000
    >>> run("(define (fact n) (if (= n 0) 1 (* n (fact (- n 1)))))  (fact 10)", env)
    3628800
    """
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env.lookup(e)
    if len(e) == 0:
        raise LispError("() has no operator")
    if e[0] in SPECIAL_FORMS:
        return SPECIAL_FORMS[e[0]](e, env)
    function = lisp_eval(e[0], env)
    arguments = [lisp_eval(operand, env) for operand in e[1:]]
    return lisp_apply(function, arguments)


def lisp_apply(function, arguments):
    """Apply the function to the list of arguments; return the result. (Given.)"""
    if isinstance(function, Function):
        if len(function.parameters) != len(arguments):
            raise LispError("wrong number of arguments")
        frame = Frame(function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    if callable(function):
        return function(arguments)
    raise LispError("not a function: " + to_lisp(function))


def exactly(count, function):
    """Return a primitive that calls function with exactly count arguments. (Given.)"""
    def primitive(arguments):
        if len(arguments) != count:
            raise LispError("wrong number of arguments")
        return function(*arguments)
    return primitive


def car(s):
    """Return the first item of the list s. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("car needs a list that is not empty: " + to_lisp(s))
    return s[0]


def cdr(s):
    """Return the list of the items of s after the first. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("cdr needs a list that is not empty: " + to_lisp(s))
    return s[1:]


def cons(x, s):
    """Return the list that has x in front of the items of the list s. (Given.)"""
    if not isinstance(s, tuple):
        raise LispError("cons needs a list as its second argument: " + to_lisp(s))
    return (x,) + s


def is_number(x):
    """Return True if x is a number of the small Lisp. (Given.)"""
    return isinstance(x, (int, float)) and not isinstance(x, bool)


BUILT_IN = {
    "true": True,
    "false": False,
    "nil": (),
    "+": exactly(2, lambda a, b: a + b),
    "-": exactly(2, lambda a, b: a - b),
    "*": exactly(2, lambda a, b: a * b),
    "/": exactly(2, lambda a, b: a / b),
    "=": exactly(2, lambda a, b: a == b),
    "<": exactly(2, lambda a, b: a < b),
    ">": exactly(2, lambda a, b: a > b),
    "not": exactly(1, lambda x: x is False),
    "car": exactly(1, car),
    "cdr": exactly(1, cdr),
    "cons": exactly(2, cons),
    "list": tuple,
    "null?": exactly(1, lambda s: s == ()),
    "number?": exactly(1, is_number),
    "symbol?": exactly(1, lambda x: isinstance(x, str)),
    "eq?": exactly(2, lambda a, b: type(a) == type(b) and a == b),
}


def global_frame():
    """Return a new global frame that binds the names of BUILT_IN. (Given.)"""
    frame = Frame(None)
    for name in BUILT_IN:
        frame.define(name, BUILT_IN[name])
    return frame


def run(program, env):
    """Evaluate every expression of the text program in env, and return the last
    value. (Given.)"""
    tokens = tokenize(program)
    value = None
    while len(tokens) > 0:
        value = lisp_eval(read_from(tokens), env)
    return value
```

---

## P16. Forms of Your Own

*Challenging · about 30 minutes · [`p16_forms_of_your_own.py`](p16_forms_of_your_own.py)*

`let` and `cond` became a call and `if` forms through Python functions
that rewrite expressions (problems 4 and 7). A *macro* puts such a
rewriting function into the hands of the person who writes in the small
Lisp. It is a function of the language that receives expressions and
returns an expression, and the interpreter evaluates what it returns.
With macros a user adds forms such as `unless` without touching the
interpreter.

```text
(define-macro (unless test value)
  (list (quote if) test (quote false) value))

(unless (= n 0) (/ 100 n))
```

To evaluate the second expression the interpreter does not evaluate the
operands. It applies the function of the macro to the two operand
*expressions*, the lists `(= n 0)` and `(/ 100 n)`. The function returns
the list `(if (= n 0) false (/ 100 n))`, which is called the expansion.
Then the interpreter evaluates the expansion in the environment of the
`unless` form, and that value is the value of the form.

The file holds the interpreter of the lecture in a short form: the
special forms do not check how they are written, and `+`, `-`, `*`, and
`/` take exactly two numbers. It also holds a class `Macro`, whose
objects have one attribute, `function`. Do two things.

1. Write `eval_define_macro(e, env)` for the special form
   `(define-macro (name parameter ...) body)`. It makes a `Function`
   with these parameters, this body, and the environment `env`. It binds
   the name in `env` to a `Macro` that holds this function, and returns
   the name. The last line of the file puts it into the table
   `SPECIAL_FORMS`.
2. Change `lisp_eval`. It evaluates the operator of a combination as
   before. If the value is a `Macro`, the operands are not evaluated:
   the function of the macro is applied to the list of the operand
   expressions, with `lisp_apply`, and the result is evaluated in `env`.
   Every other combination is evaluated as before.

```python
class LispError(Exception):
    """A mistake in a program of the small Lisp. (Given.)"""


def tokenize(text):
    """Return the list of the tokens of the string text. (Given.)"""
    return text.replace("(", " ( ").replace(")", " ) ").split()


def atom(token):
    """Return the number that the token shows, or the token itself. (Given.)"""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take one expression from the front of the list tokens; return it. (Given.)"""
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


def to_lisp(value):
    """Return a value or an expression as a string in the notation of Lisp. (Given.)"""
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, tuple):
        return "(" + " ".join([to_lisp(part) for part in value]) + ")"
    if callable(value):
        return "<primitive>"
    return str(value)


class Frame:
    """A frame of an environment: bindings of names, and a parent frame. (Given.)"""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins here."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)


class Function:
    """A function of the small Lisp: parameters, a body, an environment. (Given.)"""

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env

    def __repr__(self):
        return to_lisp(("lambda", self.parameters, self.body))


class Macro:
    """A macro: it holds the function that makes the expansion. (Given.)"""

    def __init__(self, function):
        self.function = function

    def __repr__(self):
        return "<macro>"


def eval_define(e, env):
    """Evaluate (define name expression) or (define (name parameter ...) body).
    (Given.)"""
    target, expression = e[1], e[2]
    if isinstance(target, tuple):
        target, expression = target[0], ("lambda", target[1:], expression)
    env.define(target, lisp_eval(expression, env))
    return target


def eval_if(e, env):
    """Evaluate (if test yes no). Only false is false. (Given.)"""
    if lisp_eval(e[1], env) is not False:
        return lisp_eval(e[2], env)
    return lisp_eval(e[3], env)


def eval_lambda(e, env):
    """Evaluate (lambda (parameter ...) body): make a function. (Given.)"""
    return Function(e[1], e[2], env)


def eval_quote(e, env):
    """Evaluate (quote expression): the value is the expression itself. (Given.)"""
    return e[1]


def eval_begin(e, env):
    """Evaluate (begin expression ...): the value of the last expression. (Given.)"""
    for part in e[1:-1]:
        lisp_eval(part, env)
    return lisp_eval(e[-1], env)


SPECIAL_FORMS = {
    "define": eval_define,
    "if": eval_if,
    "lambda": eval_lambda,
    "quote": eval_quote,
    "begin": eval_begin,
}


def lisp_eval(e, env):
    """Return the value of the expression e in the environment env.

    >>> env = global_frame()
    >>> program = '''
    ... (define-macro (unless test value)
    ...   (list (quote if) test (quote false) value))
    ... '''
    >>> run(program, env)
    'unless'
    >>> run("(unless (= 1 2) (+ 3 4))", env)
    7
    >>> run("(unless (= 1 1) (car nil))", env)
    False
    >>> run("(define (safe-div a b) (unless (= b 0) (/ a b)))  (safe-div 10 4)", env)
    2.5
    """
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env.lookup(e)
    if len(e) == 0:
        raise LispError("() has no operator")
    if e[0] in SPECIAL_FORMS:
        return SPECIAL_FORMS[e[0]](e, env)
    function = lisp_eval(e[0], env)
    arguments = [lisp_eval(operand, env) for operand in e[1:]]
    return lisp_apply(function, arguments)


def lisp_apply(function, arguments):
    """Apply the function to the list of arguments; return the result. (Given.)"""
    if isinstance(function, Function):
        if len(function.parameters) != len(arguments):
            raise LispError("wrong number of arguments")
        frame = Frame(function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    if callable(function):
        return function(arguments)
    raise LispError("not a function: " + to_lisp(function))


def exactly(count, function):
    """Return a primitive that calls function with exactly count arguments. (Given.)"""
    def primitive(arguments):
        if len(arguments) != count:
            raise LispError("wrong number of arguments")
        return function(*arguments)
    return primitive


def car(s):
    """Return the first item of the list s. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("car needs a list that is not empty: " + to_lisp(s))
    return s[0]


def cdr(s):
    """Return the list of the items of s after the first. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("cdr needs a list that is not empty: " + to_lisp(s))
    return s[1:]


def cons(x, s):
    """Return the list that has x in front of the items of the list s. (Given.)"""
    if not isinstance(s, tuple):
        raise LispError("cons needs a list as its second argument: " + to_lisp(s))
    return (x,) + s


def is_number(x):
    """Return True if x is a number of the small Lisp. (Given.)"""
    return isinstance(x, (int, float)) and not isinstance(x, bool)


BUILT_IN = {
    "true": True,
    "false": False,
    "nil": (),
    "+": exactly(2, lambda a, b: a + b),
    "-": exactly(2, lambda a, b: a - b),
    "*": exactly(2, lambda a, b: a * b),
    "/": exactly(2, lambda a, b: a / b),
    "=": exactly(2, lambda a, b: a == b),
    "<": exactly(2, lambda a, b: a < b),
    ">": exactly(2, lambda a, b: a > b),
    "not": exactly(1, lambda x: x is False),
    "car": exactly(1, car),
    "cdr": exactly(1, cdr),
    "cons": exactly(2, cons),
    "list": tuple,
    "null?": exactly(1, lambda s: s == ()),
    "number?": exactly(1, is_number),
    "symbol?": exactly(1, lambda x: isinstance(x, str)),
    "eq?": exactly(2, lambda a, b: type(a) == type(b) and a == b),
}


def global_frame():
    """Return a new global frame that binds the names of BUILT_IN. (Given.)"""
    frame = Frame(None)
    for name in BUILT_IN:
        frame.define(name, BUILT_IN[name])
    return frame


def run(program, env):
    """Evaluate every expression of the text program in env, and return the last
    value. (Given.)"""
    tokens = tokenize(program)
    value = None
    while len(tokens) > 0:
        value = lisp_eval(read_from(tokens), env)
    return value


def eval_define_macro(e, env):
    """Evaluate (define-macro (name parameter ...) body): bind the name to a macro.

    >>> env = global_frame()
    >>> run("(define-macro (twice e) (list (quote begin) e e))", env)
    'twice'
    >>> run("twice", env)
    <macro>
    >>> run("(define-macro (my-or a b) (list (quote if) a (quote true) b))", env)
    'my-or'
    >>> run("(my-or (= 1 1) (car nil))", env)
    True
    """
    "*** YOUR CODE HERE ***"


SPECIAL_FORMS["define-macro"] = eval_define_macro
```

---

## P17. Write the Tests: The Frame of a Call

*Intermediate · about 25 minutes · [`p17_write_the_tests_the_frame_of_a_call.py`](p17_write_the_tests_the_frame_of_a_call.py)*

In the small Lisp of the lecture, a function is made by `lambda` or by
the short form of `define`, as in `(define (double x) (+ x x))`. One rule
says what a call of such a function does.

1. The call makes a new frame. Every call makes a frame of its own, even
   a second call of the same function.
2. The parent of the new frame is the environment in which the function
   was made: the global frame for a function that is made at the top
   level, and the frame of a call for a function that is made while the
   body of that call is evaluated. Who calls the function does not
   matter for this.
3. The parameters are bound to the arguments in the new frame, and the
   body is evaluated there. A `define` in the body binds its name in the
   new frame, and in no other frame.
4. A name is looked up each time the body is evaluated, and not when the
   function is made: first in the new frame, then in its parent, and so
   on, up to the global frame. The first binding that is found is taken,
   so a parameter hides a name of the global frame, even `car` or `+`.
   To use a name that none of these frames binds is a mistake, even if
   the caller has bound it.

Somebody has written an interpreter that should follow this rule. You do
not see it, and you do not write it. You write the tests that decide
whether it is right.

One test is one call of the given function `expect` with three strings:
a program, a question, and the right answer. The call
`expect("(define (double x) (+ x x))", "(double 4)", "8")` says: "after
the program has run in a new global frame, the right answer to
`(double 4)` is 8". An answer is written as the interpreter displays a
value: `8`, `true`, `(1 2 3)`. If the right answer is a mistake, write
the word `Error`, a colon, a space, and the message:
`"Error: unknown name: y"`. Write your tests in the body of `my_tests`,
at most 7 of them.

The hidden tests try your tests on several interpreters. All of them are
wrong: each one breaks the rule in one way, and is the interpreter of the
lecture in everything else. Your tests *catch* a wrong interpreter if it
does not give the right answer to one of them: it gives another value or
another mistake, it stops while it runs the program, or it does not come
to an end. You earn points for every wrong interpreter that your tests
catch, and one test can catch several of them.

So do not ask which programs are typical. Ask where somebody who writes
an interpreter could get the rule wrong, and write a program that shows
it.

The file holds the interpreter of the lecture in a short form: the
special forms do not check how they are written, and `+`, `-`, `*`, and
`/` take exactly two numbers. It follows the rule. The given function
`ask(program, question)` returns its answer as a string, in the form
that `expect` wants. In this file `expect` displays a test, and it adds
a line if the interpreter of the file gives another answer: call
`my_tests()` to check what you expect.

- The language is that of the interpreter in the file: the special
  forms `define`, `if`, `lambda`, `quote`, and `begin`, and the names of
  the table `BUILT_IN`. It takes one expression as the body of a
  function, so use `begin` if a body needs more.
- The program must run without a mistake. The answer is the value of
  the last expression of the question, or a mistake that the interpreter
  reports itself, a `LispError`.
- A test is small. The program and the question have at most 200
  characters together, and the interpreter of the file calls functions
  at most 100 times to run the two. A call of a primitive such as `+`
  counts, a special form does not. A recursion of four or five calls
  shows what a deeper one shows.
- A test that breaks one of these rules, or that expects a wrong answer,
  catches nothing and costs points: a wrong answer would reject an
  interpreter that is right.
- Only your first 7 tests count. Of two tests with the same program and
  the same question, only the first counts.

```python
def expect(program, question, answer):
    """Say that after the program, the question should have this answer. (Given.)

    Here the function displays the test. It adds a line if the interpreter of
    this file gives another answer, and a line if the program and the question
    are too long together. The hidden tests replace it by a function that
    collects your tests.

    >>> expect("(define (double x) (+ x x))", "(double 4)", "8")
    (double 4) should give 8
    >>> expect("(define (double x) (+ x x))", "(double y)", "Error: unknown name: y")
    (double y) should give Error: unknown name: y
    >>> expect("(define (double x) (+ x x))", "(double 4)", "9")
    (double 4) should give 9
        but the interpreter of this file gives 8
    """
    print(question, "should give", answer)
    right = ask(program, question)
    if tokenize(answer) != tokenize(right):
        print("    but the interpreter of this file gives", right)
    if len(program) + len(question) > 200:
        print("    the program and the question have more than 200 characters")


def my_tests():
    """Test the interpreter: call expect once for each test, at most 7 times."""
    "*** YOUR CODE HERE ***"


# The interpreter of the lecture, in a short form. Nothing below needs to be changed.


class LispError(Exception):
    """A mistake in a program of the small Lisp. (Given.)"""


def tokenize(text):
    """Return the list of the tokens of the string text. (Given.)"""
    return text.replace("(", " ( ").replace(")", " ) ").split()


def atom(token):
    """Return the number that the token shows, or the token itself. (Given.)"""
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take one expression from the front of the list tokens; return it. (Given.)"""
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


def to_lisp(value):
    """Return a value or an expression as a string in the notation of Lisp. (Given.)"""
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, tuple):
        return "(" + " ".join([to_lisp(part) for part in value]) + ")"
    if callable(value):
        return "<primitive>"
    return str(value)


class Frame:
    """A frame of an environment: bindings of names, and a parent frame. (Given.)"""

    def __init__(self, parent):
        self.bindings = {}
        self.parent = parent

    def define(self, name, value):
        """Bind the name to the value in this frame."""
        self.bindings[name] = value

    def lookup(self, name):
        """Return the value of the name in the environment that begins here."""
        if name in self.bindings:
            return self.bindings[name]
        if self.parent is None:
            raise LispError("unknown name: " + name)
        return self.parent.lookup(name)


class Function:
    """A function of the small Lisp: parameters, a body, an environment. (Given.)"""

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env

    def __repr__(self):
        return to_lisp(("lambda", self.parameters, self.body))


def eval_define(e, env):
    """Evaluate (define name expression) or (define (name parameter ...) body).
    (Given.)"""
    target, expression = e[1], e[2]
    if isinstance(target, tuple):
        target, expression = target[0], ("lambda", target[1:], expression)
    env.define(target, lisp_eval(expression, env))
    return target


def eval_if(e, env):
    """Evaluate (if test yes no). Only false is false. (Given.)"""
    if lisp_eval(e[1], env) is not False:
        return lisp_eval(e[2], env)
    return lisp_eval(e[3], env)


def eval_lambda(e, env):
    """Evaluate (lambda (parameter ...) body): make a function. (Given.)"""
    return Function(e[1], e[2], env)


def eval_quote(e, env):
    """Evaluate (quote expression): the value is the expression itself. (Given.)"""
    return e[1]


def eval_begin(e, env):
    """Evaluate (begin expression ...): the value of the last expression. (Given.)"""
    for part in e[1:-1]:
        lisp_eval(part, env)
    return lisp_eval(e[-1], env)


SPECIAL_FORMS = {
    "define": eval_define,
    "if": eval_if,
    "lambda": eval_lambda,
    "quote": eval_quote,
    "begin": eval_begin,
}


def lisp_eval(e, env):
    """Return the value of the expression e in the environment env. (Given.)"""
    if isinstance(e, (int, float)):
        return e
    if isinstance(e, str):
        return env.lookup(e)
    if len(e) == 0:
        raise LispError("() has no operator")
    if e[0] in SPECIAL_FORMS:
        return SPECIAL_FORMS[e[0]](e, env)
    function = lisp_eval(e[0], env)
    arguments = [lisp_eval(operand, env) for operand in e[1:]]
    return lisp_apply(function, arguments)


def lisp_apply(function, arguments):
    """Apply the function to the list of arguments; return the result. (Given.)"""
    if isinstance(function, Function):
        if len(function.parameters) != len(arguments):
            raise LispError("wrong number of arguments")
        frame = Frame(function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    if callable(function):
        return function(arguments)
    raise LispError("not a function: " + to_lisp(function))


def exactly(count, function):
    """Return a primitive that calls function with exactly count arguments. (Given.)"""
    def primitive(arguments):
        if len(arguments) != count:
            raise LispError("wrong number of arguments")
        return function(*arguments)
    return primitive


def car(s):
    """Return the first item of the list s. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("car needs a list that is not empty: " + to_lisp(s))
    return s[0]


def cdr(s):
    """Return the list of the items of s after the first. (Given.)"""
    if not isinstance(s, tuple) or len(s) == 0:
        raise LispError("cdr needs a list that is not empty: " + to_lisp(s))
    return s[1:]


def cons(x, s):
    """Return the list that has x in front of the items of the list s. (Given.)"""
    if not isinstance(s, tuple):
        raise LispError("cons needs a list as its second argument: " + to_lisp(s))
    return (x,) + s


def is_number(x):
    """Return True if x is a number of the small Lisp. (Given.)"""
    return isinstance(x, (int, float)) and not isinstance(x, bool)


BUILT_IN = {
    "true": True,
    "false": False,
    "nil": (),
    "+": exactly(2, lambda a, b: a + b),
    "-": exactly(2, lambda a, b: a - b),
    "*": exactly(2, lambda a, b: a * b),
    "/": exactly(2, lambda a, b: a / b),
    "=": exactly(2, lambda a, b: a == b),
    "<": exactly(2, lambda a, b: a < b),
    ">": exactly(2, lambda a, b: a > b),
    "not": exactly(1, lambda x: x is False),
    "car": exactly(1, car),
    "cdr": exactly(1, cdr),
    "cons": exactly(2, cons),
    "list": tuple,
    "null?": exactly(1, lambda s: s == ()),
    "number?": exactly(1, is_number),
    "symbol?": exactly(1, lambda x: isinstance(x, str)),
    "eq?": exactly(2, lambda a, b: type(a) == type(b) and a == b),
}


def global_frame():
    """Return a new global frame that binds the names of BUILT_IN. (Given.)"""
    frame = Frame(None)
    for name in BUILT_IN:
        frame.define(name, BUILT_IN[name])
    return frame


def run(program, env):
    """Evaluate every expression of the text program in env, and return the last
    value. (Given.)"""
    tokens = tokenize(program)
    value = None
    while len(tokens) > 0:
        value = lisp_eval(read_from(tokens), env)
    return value


def ask(program, question):
    """Run the text program in a new global frame, and return the answer to the text
    question there: the value in the notation of Lisp, or the word Error and the
    message of a LispError. (Given.)

    >>> ask("(define (double x) (+ x x))", "(double 4)")
    '8'
    >>> ask("(define (double x) (+ x x))", "(double y)")
    'Error: unknown name: y'
    >>> ask("(define s (quote (1 2 3)))", "(cons (car s) (cdr (cdr s)))")
    '(1 3)'
    """
    env = global_frame()
    run(program, env)
    try:
        return to_lisp(run(question, env))
    except LispError as problem:
        return "Error: " + str(problem)
```

---

## P18. Read and Rewrite: A Puzzle in Lisp

*Intermediate · about 25 minutes · [`p18_read_and_rewrite_a_puzzle_in_lisp.py`](p18_read_and_rewrite_a_puzzle_in_lisp.py)*

This program is written in the small Lisp of the lecture. Its names do
not say what it computes, and the file holds no interpreter that could
run it: the program is there to be read.

```text
(define (g k i t)
  (if (null? t)
      (list (list k i))
      (if (eq? k (car (car t)))
          (cons (cons k (cons i (cdr (car t)))) (cdr t))
          (cons (car t) (g k i (cdr t))))))

(define (f s i t)
  (if (null? s)
      t
      (f (cdr s) (+ i 1) (g (car s) i t))))

(define (puzzle s)
  (f s 0 nil))
```

Read it first. The argument of `puzzle` is a list of symbols. Work out
by hand what `(puzzle (quote (a b a)))` returns, and say in one sentence
what the function does with the symbols of a list.

Then write the Python function `puzzle(s)`, which returns what the
program returns for the same list. A list of the small Lisp becomes a
list of Python, a symbol becomes a string, and a number stays a number:
the argument `(a b a)` is `["a", "b", "a"]`, the value `((x 0) (y 1))`
is `[["x", 0], ["y", 1]]`, and `nil` is `[]`. Two symbols are the same
if the two strings are equal.

The examples in the docstring have no symbol twice. What the program
does with a symbol that comes again is for you to read.

The small Lisp has no loops, so the functions of the program call
themselves, and the interpreter of the lecture cannot run it for a list
of a few hundred symbols: the calls are nested too deeply. Python has
loops. Decide what a loop has to keep from one pass to the next before
you write.

`s` is a list of at most 1200 strings, and it may be empty. Your
function returns a new list and leaves `s` as it is.

**Restrictions**

- Do not use recursion; no function may call itself.

```python
# Define your helper functions here.


def puzzle(s):
    """Return the value of (puzzle s) of the small Lisp, for a list s of strings.

    >>> puzzle(["a"])
    [['a', 0]]
    >>> puzzle(["x", "y", "z"])
    [['x', 0], ['y', 1], ['z', 2]]
    """
    "*** YOUR CODE HERE ***"
```
