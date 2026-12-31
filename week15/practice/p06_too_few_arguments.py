# Week 15 Practice - Problem 6 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p06_too_few_arguments.py

"""
# Too Few Arguments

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
"""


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
