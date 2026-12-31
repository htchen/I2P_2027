# Week 15 Practice - Problem 12 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p12_derivatives_in_lisp.py

"""
# Derivatives in Lisp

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
"""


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
