"""Week 15 example: a tower of interpreters.

Last week's calculator was a Python program. This file holds the same
calculator written in the small Lisp: calc and calc-apply are the
calc_eval and calc_apply of Week 14, and the expressions that they
evaluate are quoted lists. So three languages stand on top of each
other:

    a calculator expression   (+ 1 (* 2 3))            is evaluated by
    a program in small Lisp   (define (calc e) ...)    which is evaluated by
    a program in Python       lisp_eval, lisp_apply    which is evaluated by
    Python, a program in C, which the processor of the computer runs.

Each level is data for the level below it, and every level costs work:
the last part of the file counts how many names the interpreter looks up
in the global frame for one expression, at two levels of the tower.

Run this file:    python3 tower.py

Before you run it: (calc (quote (+ 1 2))) and (+ 1 2) have the same
value. For which of the two does the interpreter look up more names, and
about how many times more?
"""

from lisp import Frame, global_frame, lisp_apply, read, repl, run


CALCULATOR = """
(define (sum-of s)
  (if (null? s) 0 (+ (car s) (sum-of (cdr s)))))

(define (product-of s)
  (if (null? s) 1 (* (car s) (product-of (cdr s)))))

(define (calc-each s)
  (if (null? s)
      nil
      (cons (calc (car s)) (calc-each (cdr s)))))

(define (calc e)
  (if (number? e)
      e
      (calc-apply (car e) (calc-each (cdr e)))))

(define (calc-apply op args)
  (if (eq? op (quote +))
      (sum-of args)
      (if (eq? op (quote *))
          (product-of args)
          (if (eq? op (quote -))
              (- (car args) (sum-of (cdr args)))
              (if (eq? op (quote /))
                  (/ (car args) (product-of (cdr args)))
                  (quote unknown-operator))))))
"""


def calculate(text):
    """Return the value of the calculator expression text, computed by the Lisp program.

    >>> calculate("(+ 1 (* 2 3))")
    7
    >>> calculate("(- 10 (/ 12 4) 2)")
    5.0
    >>> calculate("(* (+ 1 2) (+ 3 4) (+ 5 6))")
    231
    >>> calculate("(sqrt 16)")
    'unknown-operator'
    """
    env = global_frame()
    run(CALCULATOR, env)
    return lisp_apply(env.lookup("calc"), [read(text)])


class CountingFrame(Frame):
    """A global frame that counts how often a name is looked up in it.

    Every primitive and every function of the calculator is found in the
    global frame, so the count says how much work an evaluation was.

    >>> frame = CountingFrame(None)
    >>> frame.define("x", 3)
    >>> frame.lookup("x") + frame.lookup("x")
    6
    >>> frame.lookups
    2
    """

    def __init__(self, parent):
        Frame.__init__(self, parent)
        self.lookups = 0

    def lookup(self, name):
        self.lookups = self.lookups + 1
        return Frame.lookup(self, name)


def lookups(program, question):
    """Return how many names the question looks up in the global frame.

    The text program is run first, and its lookups are not counted.

    >>> lookups("", "(+ 1 2)")
    1
    >>> lookups("(define (double x) (+ x x))", "(double 4)")
    2
    """
    env = CountingFrame(None)
    built_in = global_frame().bindings
    for name in built_in:
        env.define(name, built_in[name])
    run(program, env)
    env.lookups = 0
    run(question, env)
    return env.lookups


print("1. The calculator, written in the small Lisp")
env = global_frame()
run(CALCULATOR, env)
repl(["(calc (quote (+ 1 (* 2 3))))",
      "(calc (quote (- 10 (/ 12 4) 2)))",
      "(calc (quote (* (+ 1 2) (+ 3 4) (+ 5 6))))",
      "(calc (quote (sqrt 16)))",
      "(calc-each (quote (1 (+ 1 1) (* 3 1))))"], env)

print()
print("2. The same expression at two levels of the tower")
repl(["(+ 1 (* 2 3))", "(calc (quote (+ 1 (* 2 3))))"], env)
print("    The first line is evaluated by the interpreter in Python. In the")
print("    second line that interpreter evaluates calc, and calc evaluates the")
print("    list. The quote makes the difference: it hands the expression to")
print("    the program as data.")

print()
print("3. What a level costs: names looked up in the global frame")
print("    expression               directly   through calc")
for text in ["(+ 1 2)", "(+ 1 (* 2 3))", "(* (+ 1 2) (+ 3 4) (+ 5 6))"]:
    direct = lookups("", text)
    through = lookups(CALCULATOR, "(calc (quote " + text + "))")
    print(f"    {text:27} {direct:5} {through:14}")
print("    Every level of interpretation multiplies the work. That is the price")
print("    of a language, and the reason why the lowest levels are written with")
print("    great care.")
