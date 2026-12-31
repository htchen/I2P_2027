"""Week 15 example: programs written in the small Lisp.

The interpreter of lisp.py knows numbers, names, five special forms, and
some two dozen primitives. Everything else in this file is written in
the small Lisp itself: the list functions of the lecture, a function
that folds a list, a sort, a test for primes, functions that make
functions, and two functions that walk over an expression as data.
No line of Python in this file knows what a sort is.

Run this file:    python3 programs.py

Before you run it: the language has no loop statement and no assignment.
How does (sort s) get its work done?
"""

from lisp import global_frame, repl, run, to_lisp


LISTS = """
(define (length s)
  (if (null? s) 0 (+ 1 (length (cdr s)))))

(define (sum s)
  (if (null? s) 0 (+ (car s) (sum (cdr s)))))

(define (map f s)
  (if (null? s)
      nil
      (cons (f (car s)) (map f (cdr s)))))

(define (filter keep? s)
  (if (null? s)
      nil
      (if (keep? (car s))
          (cons (car s) (filter keep? (cdr s)))
          (filter keep? (cdr s)))))

(define (range a b)
  (if (< a b) (cons a (range (+ a 1) b)) nil))

(define (append s t)
  (if (null? s) t (cons (car s) (append (cdr s) t))))

(define (fold f start s)
  (if (null? s)
      start
      (f (car s) (fold f start (cdr s)))))
"""

SORTING = """
(define (insert x sorted)
  (if (null? sorted)
      (list x)
      (if (<= x (car sorted))
          (cons x sorted)
          (cons (car sorted) (insert x (cdr sorted))))))

(define (sort s)
  (fold insert nil s))
"""

NUMBERS = """
(define (divides? d n)
  (= (remainder n d) 0))

(define (no-divisor? n d)
  (if (> (* d d) n)
      true
      (if (divides? d n) false (no-divisor? n (+ d 1)))))

(define (prime? n)
  (if (< n 2) false (no-divisor? n 2)))
"""

FUNCTIONS = """
(define (compose f g)
  (lambda (x) (f (g x))))

(define (repeated f n)
  (if (= n 0)
      (lambda (x) x)
      (compose f (repeated f (- n 1)))))

(define (curry f)
  (lambda (a) (lambda (b) (f a b))))
"""

EXPRESSIONS = """
(define (count-atoms e)
  (if (list? e)
      (sum (map count-atoms e))
      1))

(define (swap-operands e)
  (list (car e) (car (cdr (cdr e))) (car (cdr e))))
"""


def environment(programs):
    """Return a new global frame in which every text of the list programs has run.

    >>> env = environment([LISTS, SORTING])
    >>> ask("(sort (quote (3 1 2)))", env)
    '(1 2 3)'
    >>> ask("(fold + 0 (range 1 101))", env)
    '5050'
    """
    env = global_frame()
    for program in programs:
        run(program, env)
    return env


def ask(question, env):
    """Return the value of the text question in env, in the notation of Lisp.

    >>> env = environment([LISTS, NUMBERS])
    >>> ask("(filter prime? (range 1 30))", env)
    '(2 3 5 7 11 13 17 19 23 29)'
    >>> ask("(length (filter prime? (range 1 100)))", env)
    '25'
    """
    return to_lisp(run(question, env))


env = environment([LISTS, SORTING, NUMBERS, FUNCTIONS, EXPRESSIONS])
names = [name for name in env.bindings if name not in global_frame().bindings]
print("The functions that the five programs of this file define:")
print("    " + " ".join(names[:9]))
print("    " + " ".join(names[9:]))

print()
print("1. Lists")
repl(["(range 1 6)",
      "(map (lambda (x) (* x x)) (range 1 6))",
      "(fold + 0 (map (lambda (x) (* x x)) (range 1 6)))",
      "(fold * 1 (range 1 6))",
      "(fold cons nil (quote (a b c)))",
      "(append (quote (a b)) (quote (c d)))"], env)

print()
print("2. A sort with no loop and no assignment")
repl(["(insert 4 (quote (1 3 5 7)))",
      "(sort (quote (5 2 8 1 9 3)))",
      "(sort (map (lambda (x) (remainder (* x 7) 10)) (range 0 10)))"], env)

print()
print("3. Numbers")
repl(["(prime? 91)", "(prime? 97)", "(filter prime? (range 1 40))"], env)

print()
print("4. Functions that make functions")
repl(["(define inc (lambda (x) (+ x 1)))",
      "((compose inc inc) 5)",
      "((repeated inc 10) 5)",
      "((repeated (lambda (x) (* 2 x)) 10) 1)",
      "(map ((curry +) 100) (range 1 4))"], env)

print()
print("5. An expression is a list")
repl(["(define e (quote (- 10 (* 2 3))))",
      "(count-atoms e)",
      "(eval e)",
      "(swap-operands e)",
      "(eval (swap-operands e))"], env)

print()
print("6. The limit that shows through")
repl(["(length (range 0 100))", "(length (range 0 1000))"], env)
print("    range calls itself once for every item, and every call of the small")
print("    Lisp is a few calls of Python, which stops a chain of calls that")
print("    grows too long.")
