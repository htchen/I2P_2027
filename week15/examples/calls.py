"""Week 15 example: the cycle of eval and apply, printed and counted.

lisp_eval calls lisp_apply for every combination, and lisp_apply calls
lisp_eval for the body of every function of the user. This file has an
evaluator that does the same work and reports it: it prints one line
when it begins to evaluate a combination, one line when it applies a
function of the user, and one line with every value. The indentation
shows which call waits for which.

The language is the core of the small Lisp: numbers, names, define, if,
lambda, and calls. The reader, the frames, the functions, and the
primitives come from lisp.py.

Run this file:    python3 calls.py

Before you run it: how many times is a function of the user applied
during (fib 5), when fib is the tree recursion of Week 8? And how many
times during (fib 10)?
"""

from lisp import Frame, Function, global_frame, read, to_lisp
from lisp import is_number, is_symbol, operator, operands


class Counter:
    """Counts the calls of the two functions of the evaluator.

    >>> counter = Counter(False)
    >>> watch_eval(read("(+ 1 (* 2 3))"), global_frame(), counter, 0)
    7
    >>> counter.evals, counter.applies
    (7, 0)
    """

    def __init__(self, printing):
        self.printing = printing
        self.evals = 0
        self.applies = 0

    def say(self, depth, text):
        """Print the text with an indentation of depth steps, if printing is on."""
        if self.printing:
            print("    " + "|  " * depth + text)


def watch_eval(e, env, counter, depth):
    """Return the value of e in env; count the call, and report a combination."""
    counter.evals = counter.evals + 1
    if is_number(e):
        return e
    if is_symbol(e):
        return env.lookup(e)
    counter.say(depth, f"eval {to_lisp(e)}  in {env}")
    value = watch_combination(e, env, counter, depth)
    counter.say(depth, f"= {to_lisp(value)}")
    return value


def watch_combination(e, env, counter, depth):
    """Return the value of the combination e: a special form or a call."""
    form = operator(e)
    if form == "define":
        target, expression = operands(e)
        if not is_symbol(target):
            target, expression = target[0], ("lambda", target[1:], expression)
        env.define(target, watch_eval(expression, env, counter, depth + 1))
        return target
    if form == "if":
        test, yes, no = operands(e)
        if watch_eval(test, env, counter, depth + 1) is not False:
            return watch_eval(yes, env, counter, depth + 1)
        return watch_eval(no, env, counter, depth + 1)
    if form == "lambda":
        parameters, body = operands(e)
        return Function(parameters, body, env)
    function = watch_eval(form, env, counter, depth + 1)
    arguments = []
    for operand in operands(e):
        arguments.append(watch_eval(operand, env, counter, depth + 1))
    return watch_apply(function, arguments, counter, depth + 1)


def watch_apply(function, arguments, counter, depth):
    """Apply the function to the arguments; count and report a function of the user."""
    if not isinstance(function, Function):
        return function(arguments)
    counter.applies = counter.applies + 1
    counter.say(depth, f"apply {function}  to {to_lisp(tuple(arguments))}")
    frame = Frame(function.env)
    for name, value in zip(function.parameters, arguments):
        frame.define(name, value)
    return watch_eval(function.body, frame, counter, depth + 1)


def count_calls(definition, call):
    """Return the value of the call and the numbers of evals and applies it took.

    The text definition is evaluated first, without counting.

    >>> count_calls("(define (square x) (* x x))", "(square (square 3))")
    (81, 13, 2)
    """
    env = global_frame()
    watch_eval(read(definition), env, Counter(False), 0)
    counter = Counter(False)
    value = watch_eval(read(call), env, counter, 0)
    return value, counter.evals, counter.applies


SQUARE = "(define (square x) (* x x))"
FACT = "(define (fact n) (if (= n 0) 1 (* n (fact (- n 1)))))"
FIB = "(define (fib n) (if (< n 2) n (+ (fib (- n 1)) (fib (- n 2)))))"
LOOP = "(define (count n total) (if (= n 0) total (count (- n 1) (+ total n))))"

print("1. (square (+ 1 2)): one call of a function of the user")
env = global_frame()
watch_eval(read(SQUARE), env, Counter(False), 0)
watch_eval(read("(square (+ 1 2))"), env, Counter(True), 0)

print()
print("2. (fact 1): every apply begins a new eval, in a new frame")
env = global_frame()
watch_eval(read(FACT), env, Counter(False), 0)
watch_eval(read("(fact 1)"), env, Counter(True), 0)

print()
print("3. How much work is a call?")
CALLS = [(SQUARE, "(square 7)"), (FACT, "(fact 5)"), (FACT, "(fact 10)"),
         (FIB, "(fib 5)"), (FIB, "(fib 10)"), (FIB, "(fib 15)"),
         (LOOP, "(count 10 0)"), (LOOP, "(count 100 0)")]
print("    call               value   evals   applies")
for definition, call in CALLS:
    value, evals, applies = count_calls(definition, call)
    print(f"    {call:14} {value:9}   {evals:5}   {applies:7}")
print("    fact and count grow in step with n. fib grows as the tree of Week 8")
print("    does: (fib 15) applies fib 1973 times.")
