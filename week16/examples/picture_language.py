"""Week 16 example: a language of pictures.

This file has two parts of very different size.

- The interpreter of Weeks 14 and 15 on one page: a reader, frames,
  lisp_eval and lisp_apply, three special forms, and eight built-in names.
- A table of nine entries, PICTURES. It gives the interpreter the pictures
  of rule_pictures.py as new primitives.

No line of the interpreter is changed for the pictures. The evaluator
never looks inside a value: it hands values from one primitive to the
next. So it can work with a kind of value that it has never heard of.
And the new language has names, if, recursion, and functions that return
functions from its first minute, because the interpreter had them.

Run this file:    python3 picture_language.py

Before you run it: the program (triangle 30) is written in the small
Lisp, the interpreter is written in Python, and the pictures are rules.
Can the program make the triangle of order 30, with its two thousand
million columns? And what does the interpreter answer to
(besides star star), in which one word is spelt wrongly?
"""

from rule_pictures import above, beside, blank, flip, framed, height, indented
from rule_pictures import picture, show, upside_down, width, window


# ---------------------------------------------------------------------------
# The interpreter on one page.
# ---------------------------------------------------------------------------

class LispError(Exception):
    """A mistake in a program of the small Lisp."""


def tokenize(text):
    """Return the list of the tokens of the string text.

    >>> tokenize("(beside star (flip star))")
    ['(', 'beside', 'star', '(', 'flip', 'star', ')', ')']
    """
    return text.replace("(", " ( ").replace(")", " ) ").split()


def atom(token):
    """Return the whole number that the token shows, or the token itself.

    >>> atom("42"), atom("-7"), atom("star")
    (42, -7, 'star')
    """
    try:
        return int(token)
    except ValueError:
        return token


def read_from(tokens):
    """Take one expression from the front of the list of tokens, and return it.

    >>> tokens = tokenize("(blank 3 (+ 1 1)) star")
    >>> read_from(tokens)
    ('blank', 3, ('+', 1, 1))
    >>> tokens
    ['star']
    """
    token = tokens.pop(0)
    if token == "(":
        parts = []
        while tokens[0] != ")":
            parts.append(read_from(tokens))
        tokens.pop(0)
        return tuple(parts)
    return atom(token)


class Frame:
    """A frame of an environment: bindings of names to values, and a parent frame.

    >>> g = Frame(None)
    >>> g.define("x", 3)
    >>> f = Frame(g)
    >>> f.define("y", 4)
    >>> f.lookup("x"), f.lookup("y")
    (3, 4)
    >>> try:
    ...     g.lookup("y")
    ... except LispError as error:
    ...     print("LispError:", error)
    LispError: unknown name: y
    """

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


class Function:
    """A function of the small Lisp: its parameters, its body, and its environment."""

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env


def eval_define(e, env):
    """Evaluate (define name expression) or (define (name parameter ...) body)."""
    name, expression = e[1], e[2]
    if isinstance(name, tuple):
        name, expression = name[0], ("lambda", name[1:], expression)
    env.define(name, lisp_eval(expression, env))
    return name


def eval_if(e, env):
    """Evaluate (if test yes no). Every value except false is true."""
    if lisp_eval(e[1], env) is not False:
        return lisp_eval(e[2], env)
    return lisp_eval(e[3], env)


def eval_lambda(e, env):
    """Evaluate (lambda (parameter ...) body): make a function."""
    return Function(e[1], e[2], env)


SPECIAL_FORMS = {"define": eval_define, "if": eval_if, "lambda": eval_lambda}


def lisp_eval(e, env):
    """Return the value of the expression e in the environment env.

    >>> lisp_eval(("+", 1, ("*", 2, 3)), global_frame())
    7
    >>> lisp_eval(("if", ("<", 1, 2), 10, "nobody"), global_frame())
    10
    """
    if isinstance(e, int):
        return e
    if isinstance(e, str):
        return env.lookup(e)
    if e[0] in SPECIAL_FORMS:
        return SPECIAL_FORMS[e[0]](e, env)
    function = lisp_eval(e[0], env)
    arguments = [lisp_eval(operand, env) for operand in e[1:]]
    return lisp_apply(function, arguments)


def lisp_apply(function, arguments):
    """Apply the function to the list of arguments, and return the result."""
    if isinstance(function, Function):
        frame = Frame(function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    return function(arguments)


def exactly(count, function):
    """Return a primitive that calls function with exactly count arguments.

    >>> add = exactly(2, lambda a, b: a + b)
    >>> add([3, 4])
    7
    >>> try:
    ...     add([3])
    ... except LispError as error:
    ...     print("LispError:", error)
    LispError: wrong number of arguments
    """
    def primitive(arguments):
        if len(arguments) != count:
            raise LispError("wrong number of arguments")
        return function(*arguments)
    return primitive


BUILT_IN = {
    "true": True,
    "false": False,
    "+": exactly(2, lambda a, b: a + b),
    "-": exactly(2, lambda a, b: a - b),
    "*": exactly(2, lambda a, b: a * b),
    "quotient": exactly(2, lambda a, b: a // b),
    "=": exactly(2, lambda a, b: a == b),
    "<": exactly(2, lambda a, b: a < b),
}


def global_frame():
    """Return a new global frame that binds the names of the table BUILT_IN."""
    frame = Frame(None)
    for name in BUILT_IN:
        frame.define(name, BUILT_IN[name])
    return frame


def run(program, env):
    """Evaluate every expression of the text program in env; return the last value.

    >>> env = global_frame()
    >>> run("(define (fact n) (if (= n 0) 1 (* n (fact (- n 1)))))", env)
    'fact'
    >>> run("(fact 10)", env)
    3628800
    >>> run("(define (make-adder n) (lambda (k) (+ k n))) ((make-adder 3) 4)", env)
    7
    """
    tokens = tokenize(program)
    value = None
    while len(tokens) > 0:
        value = lisp_eval(read_from(tokens), env)
    return value


# ---------------------------------------------------------------------------
# The language of pictures: one table.
# ---------------------------------------------------------------------------

PICTURES = {
    "star": picture("*"),
    "hash": picture("#"),
    "space": picture(" "),
    "blank": exactly(2, blank),
    "beside": exactly(2, beside),
    "above": exactly(2, above),
    "flip": exactly(1, flip),
    "width": exactly(1, width),
    "height": exactly(1, height),
}


def picture_frame():
    """Return a new global frame that also binds the names of the table PICTURES.

    >>> env = picture_frame()
    >>> show(run("(beside star (above star star))", env))
    **
     *
    >>> run("(width (beside hash (blank 4 2)))", env)
    5
    """
    frame = global_frame()
    for name in PICTURES:
        frame.define(name, PICTURES[name])
    return frame


# Programs in the language of pictures. Each is a Python string.

TRIANGLE = """
(define (grow small)
  (above (beside (blank (quotient (+ (width small) 1) 2) 1) small)
         (beside small (beside space small))))

(define (triangle n)
  (if (= n 0)
      star
      (grow (triangle (- n 1)))))
"""

CARPET = """
(define (three a b c) (beside a (beside b c)))

(define (ring small)
  (above (three small small small)
         (above (three small (blank (width small) (height small)) small)
                (three small small small))))

(define (carpet n)
  (if (= n 0)
      hash
      (ring (carpet (- n 1)))))
"""

HIGHER = """
(define (repeated f n)
  (if (= n 0)
      (lambda (p) p)
      (lambda (p) (f ((repeated f (- n 1)) p)))))

(define (twin p) (beside p (flip p)))
"""

# A variation: a row of n copies, written in the new language. The Python
# function row_of of pictures.py is built from repeated. This one is a
# plain recursion.
ROW = """
(define (row p n)
  (if (= n 1)
      p
      (beside p (row p (- n 1)))))
"""


def answer(text, env):
    """Run the text in env. Return its value, or the message of a LispError.

    >>> answer("(+ 1 2)", picture_frame())
    3
    >>> answer("(besides star star)", picture_frame())
    'Error: unknown name: besides'
    """
    try:
        return run(text, env)
    except LispError as error:
        return "Error: " + str(error)


# The example one_task_many_ways.py imports the interpreter of this file, so
# the demonstration runs only when the file itself is the program (see the
# end of pictures.py).
if __name__ == "__main__":
    print("1. The interpreter without pictures")
    env = global_frame()
    run("(define (fact n) (if (= n 0) 1 (* n (fact (- n 1)))))", env)
    print("    (fact 10) =", run("(fact 10)", env))
    run("(define (make-adder n) (lambda (k) (+ k n)))", env)
    print("    ((make-adder 3) 4) =", run("((make-adder 3) 4)", env))
    print("    Does it know the word star?", answer("star", env))

    print()
    print("2. Nine entries later: a language of pictures")
    env = picture_frame()
    print("    (beside (flip (above star (beside star star))) hash)")
    show(indented(run("(beside (flip (above star (beside star star))) hash)", env)))
    run(TRIANGLE, env)
    print("    (triangle 3)")
    show(indented(run("(triangle 3)", env)))
    deep = run("(triangle 30)", env)
    print(f"    (triangle 30) has {width(deep)} columns and {height(deep)} rows.")
    print("    Its last three rows begin like this:")
    show(indented(window(deep, 0, height(deep) - 3, 30, 3)))

    print()
    print("3. A program with means of abstraction of its own")
    run(CARPET, env)
    print("    (carpet 2)")
    show(indented(run("(carpet 2)", env)))
    print("    (width (carpet 5)) =", run("(width (carpet 5))", env))

    print()
    print("4. Functions that take and return functions came with the interpreter")
    run(HIGHER, env)
    print("    ((repeated twin 2) (triangle 1))")
    show(indented(run("((repeated twin 2) (triangle 1))", env)))
    run(ROW, env)
    print("    (row ((repeated grow 2) star) 3)")
    show(indented(run("(row ((repeated grow 2) star) 3)", env)))

    print()
    print("5. Mistakes are reported in the words of the new language")
    print("    (besides star star)  ->", answer("(besides star star)", env))
    print("    (beside star)        ->", answer("(beside star)", env))

    print()
    print("6. The language grows by a line of the table")
    env.define("frame", exactly(1, framed))
    env.define("upside-down", exactly(1, upside_down))
    print("    (frame (beside (triangle 2) (upside-down (triangle 2))))")
    show(indented(run("(frame (beside (triangle 2) (upside-down (triangle 2))))", env)))
