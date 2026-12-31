# Week 15 Practice - Problem 16 - Challenging (about 30 minutes)
# Check the examples:  python3 -m doctest p16_forms_of_your_own.py

"""
# Forms of Your Own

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
