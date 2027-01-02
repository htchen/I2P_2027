# Week 15 Practice - Problem 17 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p17_write_the_tests_the_frame_of_a_call.py

"""
# Write the Tests: The Frame of a Call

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
"""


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
