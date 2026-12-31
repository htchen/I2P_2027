"""Week 15 example: the small Lisp, complete, in one file.

This is the interpreter of the lecture: the reader of Week 14, frames and
functions as objects, five special forms, lisp_eval and lisp_apply, and a
table of primitives. A few primitives are added to those of the lecture:
<=, >=, remainder, eq?, number?, symbol?, list?, and apply.

Run it and type expressions:    python3 lisp.py
Leave it with Ctrl-D (on Windows: Ctrl-Z and Enter).

    lisp> (define (square x) (* x x))
    square
    lisp> (square (+ 3 4))
    49
    lisp> (define (fact n) (if (= n 0) 1 (* n (fact (- n 1)))))
    fact
    lisp> (fact 10)
    3628800

The other examples of this week import the interpreter from this file:

    from lisp import global_frame, run, repl

The doctests are checked with:  python3 -m doctest lisp.py
"""


class LispError(Exception):
    """A mistake in a program of the small Lisp."""


# ----- The reader (Week 14) -----------------------------------------------

def tokenize(text):
    """Return the list of the tokens of the string text.

    >>> tokenize("(define (square x) (* x x))")
    ['(', 'define', '(', 'square', 'x', ')', '(', '*', 'x', 'x', ')', ')']
    """
    spaced = text.replace("(", " ( ").replace(")", " ) ")
    return spaced.split()


def atom(token):
    """Return the number that token shows, or token itself if it shows none.

    >>> atom("42"), atom("-3.5"), atom("null?")
    (42, -3.5, 'null?')
    """
    try:
        return int(token)
    except ValueError:
        try:
            return float(token)
        except ValueError:
            return token


def read_from(tokens):
    """Take the tokens of one expression from the front of the list, and return it.

    >>> tokens = tokenize("(+ 1 2) x")
    >>> read_from(tokens)
    ('+', 1, 2)
    >>> tokens
    ['x']
    """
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
    """Return the expression that the string text shows.

    >>> read("(if (= n 0) 1 (* n (fact (- n 1))))")
    ('if', ('=', 'n', 0), 1, ('*', 'n', ('fact', ('-', 'n', 1))))
    """
    tokens = tokenize(text)
    expression = read_from(tokens)
    if len(tokens) > 0:
        raise LispError("unexpected " + tokens[0])
    return expression


def to_lisp(value):
    """Return the value or the expression as a string in the notation of Lisp.

    >>> to_lisp(("+", 1, ("*", 2, 3))), to_lisp(True), to_lisp(()), to_lisp(sum)
    ('(+ 1 (* 2 3))', 'true', '()', '<primitive>')
    """
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, tuple):
        return "(" + " ".join([to_lisp(part) for part in value]) + ")"
    if callable(value):
        return "<primitive>"
    return str(value)


# ----- Expressions --------------------------------------------------------

def is_number(x):
    """Return True if x is a number of the small Lisp.

    >>> is_number(3), is_number(2.5), is_number(True), is_number("x")
    (True, True, False, False)
    """
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def is_symbol(x):
    """Return True if x is a symbol."""
    return isinstance(x, str)


def operator(e):
    """Return the operator of the combination e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the combination e."""
    return e[1:]


# ----- Frames and functions -----------------------------------------------

class Frame:
    """A frame of an environment: bindings of names to values, and a parent frame.

    >>> g = Frame(None)
    >>> g.define("x", 3)
    >>> f1 = Frame(g)
    >>> f1.define("y", 4)
    >>> f1.lookup("x") + f1.lookup("y")
    7
    >>> f1, f1.parent
    (<frame y=4>, <global frame>)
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

    def __repr__(self):
        if self.parent is None:
            return "<global frame>"
        items = self.bindings.items()
        pairs = [f"{name}={value}" for name, value in items]
        return "<frame " + ", ".join(pairs) + ">"


class Function:
    """A function of the small Lisp that a lambda expression made.

    >>> f = Function(("x",), ("*", "x", "x"), Frame(None))
    >>> f
    (lambda (x) (* x x))
    >>> f.env
    <global frame>
    """

    def __init__(self, parameters, body, env):
        self.parameters = parameters
        self.body = body
        self.env = env

    def __repr__(self):
        return to_lisp(("lambda", self.parameters, self.body))


# ----- Special forms ------------------------------------------------------

def check_form(e, count):
    """Raise a LispError unless the special form e has count parts after its keyword."""
    if len(operands(e)) != count:
        raise LispError("wrong number of parts in " + to_lisp(e))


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


def eval_if(e, env):
    """Evaluate (if test yes no): only one of the parts yes and no is evaluated."""
    check_form(e, 3)
    test, yes, no = operands(e)
    if lisp_eval(test, env) is not False:
        return lisp_eval(yes, env)
    return lisp_eval(no, env)


def eval_lambda(e, env):
    """Evaluate (lambda (parameter ...) body): make a function of the small Lisp."""
    check_form(e, 2)
    parameters, body = operands(e)
    ok = isinstance(parameters, tuple) and all([is_symbol(p) for p in parameters])
    if not ok:
        raise LispError("the parameters must be names: " + to_lisp(parameters))
    return Function(parameters, body, env)


def eval_quote(e, env):
    """Evaluate (quote expression): the value is the expression itself."""
    check_form(e, 1)
    return operands(e)[0]


def eval_begin(e, env):
    """Evaluate (begin expression ...): the value is that of the last expression."""
    if len(operands(e)) == 0:
        raise LispError("wrong number of parts in " + to_lisp(e))
    for part in operands(e)[:-1]:
        lisp_eval(part, env)
    return lisp_eval(operands(e)[-1], env)


SPECIAL_FORMS = {
    "define": eval_define,
    "if": eval_if,
    "lambda": eval_lambda,
    "quote": eval_quote,
    "begin": eval_begin,
}


# ----- eval and apply -----------------------------------------------------

def lisp_eval(e, env):
    """Return the value of the expression e in the environment env.

    >>> env = global_frame()
    >>> lisp_eval(read("(* (+ 1 2) (- 10 4))"), env)
    18
    >>> lisp_eval(read("(define (square x) (* x x))"), env)
    'square'
    >>> lisp_eval(read("(square (square 3))"), env)
    81
    >>> lisp_eval(read("((lambda (a b) (if (< a b) a b)) 7 5)"), env)
    5
    """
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


def lisp_apply(function, arguments):
    """Apply the function to the list of arguments, and return the result.

    >>> square = Function(("x",), ("*", "x", "x"), global_frame())
    >>> lisp_apply(square, [7])
    49
    >>> lisp_apply(sum, [1, 2, 3])
    6
    """
    if isinstance(function, Function):
        check_count(len(function.parameters), len(arguments))
        frame = Frame(function.env)
        for name, value in zip(function.parameters, arguments):
            frame.define(name, value)
        return lisp_eval(function.body, frame)
    if callable(function):
        return function(arguments)
    raise LispError("not a function: " + to_lisp(function))


# ----- Primitives ---------------------------------------------------------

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


def same(a, b):
    """Return True if a and b are the same number, symbol, truth value, or list."""
    return type(a) == type(b) and a == b


def remainder(a, b):
    """Return the remainder of the division of the integer a by the integer b."""
    if isinstance(a, float) or isinstance(b, float):
        raise LispError("remainder needs integers")
    if b == 0:
        raise LispError("remainder: division by zero")
    return a % b


def apply_to_list(function, arguments):
    """Apply a function of the small Lisp to the items of a list of the small Lisp."""
    if not isinstance(arguments, tuple):
        raise LispError("apply needs a list of arguments: " + to_lisp(arguments))
    return lisp_apply(function, list(arguments))


BUILT_IN = {
    "true": True,
    "false": False,
    "nil": (),
    "+": numeric(sum),
    "-": numeric(subtract),
    "*": numeric(product),
    "/": numeric(divide),
    "=": numeric(exactly(2, lambda a, b: a == b)),
    "<": numeric(exactly(2, lambda a, b: a < b)),
    ">": numeric(exactly(2, lambda a, b: a > b)),
    "<=": numeric(exactly(2, lambda a, b: a <= b)),
    ">=": numeric(exactly(2, lambda a, b: a >= b)),
    "remainder": numeric(exactly(2, remainder)),
    "not": exactly(1, lambda x: x is False),
    "car": exactly(1, car),
    "cdr": exactly(1, cdr),
    "cons": exactly(2, cons),
    "list": tuple,
    "null?": exactly(1, lambda s: s == ()),
    "eq?": exactly(2, same),
    "number?": exactly(1, is_number),
    "symbol?": exactly(1, is_symbol),
    "list?": exactly(1, lambda x: isinstance(x, tuple)),
    "apply": exactly(2, apply_to_list),
}


def global_frame():
    """Return a new global frame that binds the names of the table BUILT_IN.

    >>> env = global_frame()
    >>> env.lookup("nil"), env.lookup("true")
    ((), True)
    >>> run("(define x 5) (eval (list (quote *) x x))", env)
    25
    """
    frame = Frame(None)
    for name in BUILT_IN:
        frame.define(name, BUILT_IN[name])
    frame.define("eval", exactly(1, lambda e: lisp_eval(e, frame)))
    return frame


# ----- Programs and sessions ----------------------------------------------

def run(program, env):
    """Evaluate every expression of the text program, and return the last value.

    >>> env = global_frame()
    >>> run("(define (double x) (+ x x))  (double (double 5))", env)
    20
    """
    tokens = tokenize(program)
    value = None
    while len(tokens) > 0:
        value = lisp_eval(read_from(tokens), env)
    return value


def rep(line, env):
    """Read the line, evaluate it in env, and print its value or the error in it.

    >>> env = global_frame()
    >>> rep("(cons 1 (quote (2 3)))", env)
    (1 2 3)
    >>> rep("(car (quote ()))", env)
    Error: car needs a list that is not empty: ()
    >>> rep("(+ 1 (* 2 3", env)
    Error: unexpected end of input
    >>> rep("(/ 1 0)", env)
    Error: division by zero
    """
    try:
        print(to_lisp(lisp_eval(read(line), env)))
    except (LispError, ZeroDivisionError) as problem:
        print("Error:", problem)
    except RecursionError:
        print("Error: too many nested calls")


def repl(lines, env):
    """Read, evaluate, and print each of the lines in the environment env.

    >>> repl(["(define (fact n) (if (= n 0) 1 (* n (fact (- n 1)))))", "(fact 5)"],
    ...      global_frame())
    lisp> (define (fact n) (if (= n 0) 1 (* n (fact (- n 1)))))
    fact
    lisp> (fact 5)
    120
    """
    for line in lines:
        print("lisp>", line)
        rep(line, env)


def session():
    """Read lines from the keyboard until the input ends, and answer each."""
    env = global_frame()
    while True:
        try:
            line = input("lisp> ")
        except EOFError:
            print()
            print("Goodbye.")
            return
        if line.strip() != "":
            rep(line, env)


# Python binds the name __name__ to "__main__" in the file that is run as a
# program, and to the name of the module in a file that is imported. So the
# keyboard loop starts with `python3 lisp.py`, and it does not start when
# another example says `from lisp import ...`.
if __name__ == "__main__":
    session()
