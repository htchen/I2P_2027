"""Week 15 example: one program, two rules of scope.

When a function is applied, its body is evaluated in a new frame. Which
frame is the parent of that new frame?

    lexical scope    the frame in which the function was made
    dynamic scope    the frame from which the function is called

The evaluator of this file takes the rule as an argument, so the same
program can be run under both rules. It evaluates the core of the small
Lisp: numbers, names, define, if, lambda, and calls. The reader, the
frames, the functions, and the primitives come from lisp.py.

Run this file:    python3 scope.py

Before you run it: read the four programs at the end of the file, and
write down for each what it gives under each rule.
"""

from lisp import Frame, Function, LispError, global_frame, read_from, to_lisp, tokenize
from lisp import is_number, is_symbol, operator, operands


def scope_eval(e, env, dynamic):
    """Return the value of e in env; dynamic says which rule of scope is used.

    >>> env = global_frame()
    >>> scope_eval(("define", "n", 100), env, False)
    'n'
    >>> scope_eval(("define", ("show",), "n"), env, False)
    'show'
    >>> scope_eval(("define", ("caller", "n"), ("show",)), env, False)
    'caller'
    >>> scope_eval(("caller", 5), env, False), scope_eval(("caller", 5), env, True)
    (100, 5)
    """
    if is_number(e):
        return e
    if is_symbol(e):
        return env.lookup(e)
    form = operator(e)
    if form == "define":
        target, expression = operands(e)
        if not is_symbol(target):
            target, expression = target[0], ("lambda", target[1:], expression)
        env.define(target, scope_eval(expression, env, dynamic))
        return target
    if form == "if":
        test, yes, no = operands(e)
        if scope_eval(test, env, dynamic) is not False:
            return scope_eval(yes, env, dynamic)
        return scope_eval(no, env, dynamic)
    if form == "lambda":
        parameters, body = operands(e)
        return Function(parameters, body, env)
    function = scope_eval(form, env, dynamic)
    arguments = [scope_eval(operand, env, dynamic) for operand in operands(e)]
    return scope_apply(function, arguments, env, dynamic)


def scope_apply(function, arguments, env, dynamic):
    """Apply the function to the arguments; env is the environment of the call."""
    if not isinstance(function, Function):
        return function(arguments)
    if dynamic:
        frame = Frame(env)             # under the frame of the caller
    else:
        frame = Frame(function.env)    # under the frame where the function was made
    for name, value in zip(function.parameters, arguments):
        frame.define(name, value)
    return scope_eval(function.body, frame, dynamic)


def answer(program, dynamic):
    """Run the program in a new global frame; return its last value as a string.

    If the program stops with a mistake, the result is the message.

    >>> adder = "(define (make-adder n) (lambda (k) (+ n k)))  ((make-adder 3) 4)"
    >>> answer(adder, False)
    '7'
    >>> answer(adder, True)
    'Error: unknown name: n'
    """
    env = global_frame()
    tokens = tokenize(program)
    value = None
    try:
        while len(tokens) > 0:
            value = scope_eval(read_from(tokens), env, dynamic)
    except LispError as problem:
        return "Error: " + str(problem)
    return to_lisp(value)


def compare(title, program):
    """Print the program and what it gives under each of the two rules."""
    print(title)
    for line in program.strip().split("\n"):
        print("    " + line)
    print("    lexical scope:", answer(program, False))
    print("    dynamic scope:", answer(program, True))
    print()


NO_FREE_NAME = """
(define (square x) (* x x))
(define (sum-of-squares a b) (+ (square a) (square b)))
(sum-of-squares 3 4)
"""

FREE_NAME = """
(define n 100)
(define (show-n) n)
(define (caller n) (show-n))
(caller 5)
"""

RETURNED_FUNCTION = """
(define (make-adder n) (lambda (k) (+ n k)))
(define add3 (make-adder 3))
(add3 4)
"""

SAME_NAME = """
(define (twice f n) (f (f n)))
(define (add-twice n x) (twice (lambda (y) (+ y n)) x))
(add-twice 10 1)
"""

compare("1. Every name of a body is a parameter or a global name", NO_FREE_NAME)
compare("2. A body uses a name that its caller has too", FREE_NAME)
compare("3. A function leaves the call that made it", RETURNED_FUNCTION)
compare("4. A function is passed to a function that has a parameter n", SAME_NAME)

print("Under lexical scope a body can be understood where it is written:")
print("the n of (lambda (y) (+ y n)) is the n of add-twice, 10, and the")
print("answer is 1 + 10 + 10. Under dynamic scope the same n means the")
print("parameter n of twice, the function that happens to call it. The first")
print("call adds 1 and 1, the second adds 2 and 1, and whoever wrote twice")
print("could have broken add-twice by choosing another name.")
