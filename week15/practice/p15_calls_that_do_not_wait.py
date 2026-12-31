# Week 15 Practice - Problem 15 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p15_calls_that_do_not_wait.py

"""
# Calls That Do Not Wait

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

## Restrictions

- Do not import anything.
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
