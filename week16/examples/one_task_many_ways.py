"""Week 16 example: one task, many ways.

The task is small: add up the squares of the odd numbers from 1 to n. For
n = 9 the answer is 1 + 9 + 25 + 49 + 81 = 165. It is sum_odd_squares of
Week 7, which comes from SICP section 2.2.3.

This file solves it ten times, twice in the style of each part of the
course.

    Part I    Elements of Programming     a formula; a loop
    Part II   Abstraction with Functions  a recursion; a function as argument
    Part III  Abstraction with Data       a sequence; an expression as data
    Part IV   Modularity and State        an object; a generator
    Part V    Programs as Data            a stream; a program in the small Lisp

All ten return the same number. They differ in what is easy to change,
in what they need to keep, and in the questions that they can answer
without being written again. The end of the demonstration shows three
such questions.

Run this file:    python3 one_task_many_ways.py

Before you run it: which of the ten ways can answer for n = 10 ** 18 at
once? Which one fails for n = 5001, and why? And which ways can find the
first odd number at which the sum is greater than one million, without
being told where to stop?
"""

from functools import reduce

from picture_language import global_frame, run
from sicp import stream, stream_first, stream_rest


# ---------------------------------------------------------------------------
# Part I. Elements of Programming (Weeks 1 to 3)
# ---------------------------------------------------------------------------

def by_a_formula(n):
    """Return the sum of the squares of the odd numbers from 1 to n.

    An expression, as in Week 1. With m odd numbers the sum is
    m * (2m - 1) * (2m + 1) / 3.

    >>> by_a_formula(9), by_a_formula(10), by_a_formula(1), by_a_formula(0)
    (165, 165, 1, 0)
    """
    m = (n + 1) // 2
    return m * (2 * m - 1) * (2 * m + 1) // 3


def with_a_loop(n):
    """Return the same sum. A while statement and two names that change (Week 3).

    >>> with_a_loop(9), with_a_loop(10), with_a_loop(1), with_a_loop(0)
    (165, 165, 1, 0)
    """
    total = 0
    k = 1
    while k <= n:
        total = total + k * k
        k = k + 2
    return total


# ---------------------------------------------------------------------------
# Part II. Abstraction with Functions (Weeks 4 and 5)
# ---------------------------------------------------------------------------

def with_a_recursion(n):
    """Return the same sum. The function calls itself for a smaller n (Week 4).

    >>> with_a_recursion(9), with_a_recursion(10), with_a_recursion(1)
    (165, 165, 1)
    >>> with_a_recursion(0)
    0
    """
    if n < 1:
        return 0
    if n % 2 == 0:
        return with_a_recursion(n - 1)
    return n * n + with_a_recursion(n - 2)


def summation(term, a, following, b):
    """Return term(a) + term(following(a)) + ..., for the values from a up to b.

    The pattern "add up something for a series of values" has a name, and
    what changes from use to use is passed as a function (Week 5).

    >>> summation(lambda k: k, 1, lambda k: k + 1, 100)
    5050
    """
    total = 0
    while a <= b:
        total = total + term(a)
        a = following(a)
    return total


def with_functions_as_arguments(n):
    """Return the same sum, as one use of summation.

    >>> with_functions_as_arguments(9), with_functions_as_arguments(0)
    (165, 0)
    """
    return summation(lambda k: k * k, 1, lambda k: k + 2, n)


# ---------------------------------------------------------------------------
# Part III. Abstraction with Data (Weeks 6 to 9)
# ---------------------------------------------------------------------------

def with_a_sequence(n):
    """Return the same sum. Four steps that meet at a sequence (Week 7):
    enumerate the numbers, keep the odd ones, square each, add them up.

    >>> with_a_sequence(9), with_a_sequence(0)
    (165, 0)
    """
    numbers = range(1, n + 1)
    odd = [k for k in numbers if k % 2 == 1]
    squares = [k * k for k in odd]
    return reduce(lambda a, b: a + b, squares, 0)


def as_expression(n):
    """Return an expression whose value is the sum, as a nested tuple (Week 9).

    The function computes nothing. It writes down what is to be computed.

    >>> as_expression(5)
    ('+', ('*', 1, 1), ('*', 3, 3), ('*', 5, 5))
    >>> as_expression(0)
    ('+',)
    """
    return ("+",) + tuple([("*", k, k) for k in range(1, n + 1, 2)])


def value(e):
    """Return the value of an expression with the operators + and *.

    >>> value(("+", ("*", 1, 1), ("*", 3, 3), ("*", 5, 5))), value(("+",)), value(7)
    (35, 0, 7)
    """
    if not isinstance(e, tuple):
        return e
    numbers = [value(operand) for operand in e[1:]]
    if e[0] == "+":
        return sum(numbers)
    return reduce(lambda a, b: a * b, numbers, 1)


def with_an_expression(n):
    """Return the same sum: write the expression, then evaluate it.

    >>> with_an_expression(9), with_an_expression(0)
    (165, 0)
    """
    return value(as_expression(n))


# ---------------------------------------------------------------------------
# Part IV. Modularity and State (Weeks 10 to 12)
# ---------------------------------------------------------------------------

class Total:
    """An object that keeps a sum and knows how many numbers went into it.

    >>> t = Total()
    >>> t.add(4)
    >>> t.add(6)
    >>> t.sum, t.count
    (10, 2)
    """

    def __init__(self):
        self.sum = 0
        self.count = 0

    def add(self, x):
        """Add the number x to the sum."""
        self.sum = self.sum + x
        self.count = self.count + 1


def with_an_object(n):
    """Return the same sum. An object holds the state (Week 11).

    >>> with_an_object(9), with_an_object(0)
    (165, 0)
    """
    total = Total()
    for k in range(1, n + 1, 2):
        total.add(k * k)
    return total.sum


def odd_squares():
    """Yield the squares of the odd numbers 1, 3, 5, ... without end (Week 12).

    >>> g = odd_squares()
    >>> next(g), next(g), next(g)
    (1, 9, 25)
    """
    k = 1
    while True:
        yield k * k
        k = k + 2


def with_a_generator(n):
    """Return the same sum. The squares are made on demand, and the loop
    stops asking when it has enough.

    >>> with_a_generator(9), with_a_generator(10), with_a_generator(0)
    (165, 165, 0)
    """
    total = 0
    for square in odd_squares():
        if square > n * n:
            return total
        total = total + square


def first_above(limit):
    """Return the first odd number at which the sum is greater than limit,
    and the sum at that number. The generator is asked until the answer is there.

    >>> first_above(100)
    (9, 165)
    """
    total = 0
    k = -1
    for square in odd_squares():
        total = total + square
        k = k + 2
        if total > limit:
            return k, total


# ---------------------------------------------------------------------------
# Part V. Programs as Data (Weeks 13 to 15)
# ---------------------------------------------------------------------------

def running_sums(k, total):
    """Return the stream of the sums total + k * k, total + k * k + (k + 2) ** 2,
    and so on without end (Week 13).

    >>> s = running_sums(1, 0)
    >>> stream_first(s), stream_first(stream_rest(s)), s
    (1, 10, stream(1, stream(10, <promise>)))
    """
    total = total + k * k
    return stream(total, lambda: running_sums(k + 2, total))


SUMS = running_sums(1, 0)


def with_a_stream(n):
    """Return the same sum. It is an item of the stream SUMS, which holds the
    answers for all n at once, and computes each of them at most once.

    >>> with_a_stream(9), with_a_stream(10), with_a_stream(1), with_a_stream(0)
    (165, 165, 1, 0)
    """
    if n < 1:
        return 0
    s = SUMS
    for _ in range((n + 1) // 2 - 1):
        s = stream_rest(s)
    return stream_first(s)


def first_above_in_stream(limit):
    """Return what first_above returns, read from the stream SUMS.

    >>> first_above_in_stream(100)
    (9, 165)
    """
    s = SUMS
    k = 1
    while stream_first(s) <= limit:
        s = stream_rest(s)
        k = k + 2
    return k, stream_first(s)


PROGRAM = """
(define (from k n)
  (if (< n k)
      0
      (+ (* k k) (from (+ k 2) n))))

(define (sum-odd-squares n) (from 1 n))
"""

LISP = global_frame()
run(PROGRAM, LISP)


def with_an_interpreter(n):
    """Return the same sum. The program is a text in the small Lisp, and the
    interpreter of picture_language.py runs it (Weeks 14 and 15).

    >>> with_an_interpreter(9), with_an_interpreter(10), with_an_interpreter(0)
    (165, 165, 0)
    """
    return run(f"(sum-odd-squares {n})", LISP)


WAYS = [
    ("I", "a formula", by_a_formula),
    ("I", "a loop", with_a_loop),
    ("II", "a recursion", with_a_recursion),
    ("II", "a function as argument", with_functions_as_arguments),
    ("III", "a sequence", with_a_sequence),
    ("III", "an expression as data", with_an_expression),
    ("IV", "an object", with_an_object),
    ("IV", "a generator", with_a_generator),
    ("V", "a stream", with_a_stream),
    ("V", "a program in the small Lisp", with_an_interpreter),
]

print("1. Ten ways, one answer")
print("    Part  Way                          n = 9   n = 100")
for part, name, function in WAYS:
    print(f"    {part:5} {name:28} {function(9):5} {function(100):9}")
agree = all([function(n) == by_a_formula(n) for _, _, function in WAYS
             for n in range(61)])
print("    Do all ten agree for every n from 0 to 60?", agree)

print()
print("2. A very large n")
print("    by_a_formula(10 ** 18) =", by_a_formula(10 ** 18))
print("    The formula does a few multiplications, whatever n is.")
try:
    print("    with_a_recursion(5001) =", with_a_recursion(5001))
except RecursionError:
    print("    with_a_recursion(5001): RecursionError. It needs 2501 frames at once,")
    print("    and Python allows about 1000. The loop needs one frame.")
print("    with_a_loop(5001) =", with_a_loop(5001))

print()
print("3. A changed task: the cubes of the numbers 3, 6, 9, ... up to 30")
print("    summation with other arguments:",
      summation(lambda k: k ** 3, 3, lambda k: k + 3, 30))
print("    the sequence with other steps: ",
      sum([k ** 3 for k in range(1, 31) if k % 3 == 0]))
print("    Only what is different was written again.")

print()
print("4. A question without a known end")
print("    At which odd number is the sum greater than one million for the first time?")
k, total = first_above(10 ** 6)
print("    The generator says: at", k, "where the sum is", total)
k, total = first_above_in_stream(10 ** 6)
print("    The stream says:    at", k, "where the sum is", total)
print("    Both make the numbers on demand, so nobody had to guess where to stop.")

print()
print("5. The answer as a program")
print("    as_expression(7) =", as_expression(7))
print("    value(as_expression(7)) =", value(as_expression(7)))
print("    The same task as a text in the small Lisp:")
for line in PROGRAM.split("\n"):
    if line != "":
        print("        " + line)
print("    (sum-odd-squares 7) =", run("(sum-odd-squares 7)", LISP))
