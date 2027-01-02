# Week 15 Practice - Problem 18 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p18_read_and_rewrite_a_puzzle_in_lisp.py

"""
# Read and Rewrite: A Puzzle in Lisp

This program is written in the small Lisp of the lecture. Its names do
not say what it computes, and the file holds no interpreter that could
run it: the program is there to be read.

```text
(define (g k i t)
  (if (null? t)
      (list (list k i))
      (if (eq? k (car (car t)))
          (cons (cons k (cons i (cdr (car t)))) (cdr t))
          (cons (car t) (g k i (cdr t))))))

(define (f s i t)
  (if (null? s)
      t
      (f (cdr s) (+ i 1) (g (car s) i t))))

(define (puzzle s)
  (f s 0 nil))
```

Read it first. The argument of `puzzle` is a list of symbols. Work out
by hand what `(puzzle (quote (a b a)))` returns, and say in one sentence
what the function does with the symbols of a list.

Then write the Python function `puzzle(s)`, which returns what the
program returns for the same list. A list of the small Lisp becomes a
list of Python, a symbol becomes a string, and a number stays a number:
the argument `(a b a)` is `["a", "b", "a"]`, the value `((x 0) (y 1))`
is `[["x", 0], ["y", 1]]`, and `nil` is `[]`. Two symbols are the same
if the two strings are equal.

The examples in the docstring have no symbol twice. What the program
does with a symbol that comes again is for you to read.

The small Lisp has no loops, so the functions of the program call
themselves, and the interpreter of the lecture cannot run it for a list
of a few hundred symbols: the calls are nested too deeply. Python has
loops. Decide what a loop has to keep from one pass to the next before
you write.

`s` is a list of at most 1200 strings, and it may be empty. Your
function returns a new list and leaves `s` as it is.

## Restrictions

- Do not use recursion; no function may call itself.
"""


# Define your helper functions here.


def puzzle(s):
    """Return the value of (puzzle s) of the small Lisp, for a list s of strings.

    >>> puzzle(["a"])
    [['a', 0]]
    >>> puzzle(["x", "y", "z"])
    [['x', 0], ['y', 1], ['z', 2]]
    """
    "*** YOUR CODE HERE ***"
