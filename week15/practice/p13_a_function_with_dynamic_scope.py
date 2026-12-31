# Week 15 Practice - Problem 13 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p13_a_function_with_dynamic_scope.py

"""
# A Function With Dynamic Scope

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
"""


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
