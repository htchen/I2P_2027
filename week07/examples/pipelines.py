"""Week 7 example: sequences as conventional interfaces.

A computation is written as a chain of stages: enumerate, filter, map, and
reduce. What passes from one stage to the next is always a sequence, so the
stages can be combined freely.

Run this file:    python3 pipelines.py

Each computation appears three times: as a loop, as a pipeline of map,
filter, and reduce, and as a comprehension. Check that the three agree, and
decide which one you would rather read.
"""

from functools import reduce
from operator import add, mul


# ---------------------------------------------------------------------------
# The three patterns, for any Python sequence
# ---------------------------------------------------------------------------

def map_list(f, s):
    """Return the list of f(x) for every item x of the sequence s.

    >>> map_list(abs, [-1, 2, -3])
    [1, 2, 3]
    """
    return [f(x) for x in s]


def filter_list(keep, s):
    """Return the list of the items x of the sequence s for which keep(x) is true.

    >>> filter_list(is_odd, range(1, 8))
    [1, 3, 5, 7]
    """
    return [x for x in s if keep(x)]


def reduce_list(combine, s, start):
    """Combine start with the items of the sequence s, from left to right.

    >>> reduce_list(add, [1, 2, 3, 4], 0)
    10
    >>> reduce_list(mul, [1, 2, 3, 4], 1)
    24
    >>> reduce_list(add, [], 0)
    0
    """
    result = start
    for x in s:
        result = combine(result, x)
    return result


def square(x):
    """Return the square of x."""
    return x * x


def is_odd(x):
    """Return True if the integer x is odd."""
    return x % 2 == 1


def is_even(x):
    """Return True if the integer x is even."""
    return x % 2 == 0


def fib(k):
    """Return the Fibonacci number F(k).

    >>> [fib(k) for k in range(8)]
    [0, 1, 1, 2, 3, 5, 8, 13]
    """
    a, b = 0, 1
    for _ in range(k):
        a, b = b, a + b
    return a


# ---------------------------------------------------------------------------
# The sum of the squares of the odd integers from 1 to n
# ---------------------------------------------------------------------------

def sum_odd_squares_loop(n):
    """Return the sum of the squares of the odd integers from 1 to n, with a loop.

    >>> sum_odd_squares_loop(5)
    35
    """
    result, k = 0, 1
    while k <= n:
        if k % 2 == 1:
            result = result + k * k
        k = k + 1
    return result


def sum_odd_squares(n):
    """Return the sum of the squares of the odd integers from 1 to n, as a pipeline.

    >>> sum_odd_squares(5)
    35
    """
    return reduce_list(add, map_list(square, filter_list(is_odd, range(1, n + 1))), 0)


def sum_odd_squares_short(n):
    """Return the sum of the squares of the odd integers from 1 to n, in one line.

    >>> sum_odd_squares_short(5)
    35
    """
    return sum([k * k for k in range(1, n + 1) if k % 2 == 1])


# ---------------------------------------------------------------------------
# The even Fibonacci numbers among F(0), ..., F(n)
# ---------------------------------------------------------------------------

def even_fibs(n):
    """Return the list of the even numbers among F(0), ..., F(n), as a pipeline.

    >>> even_fibs(10)
    [0, 2, 8, 34]
    """
    return filter_list(is_even, map_list(fib, range(n + 1)))


def even_fibs_short(n):
    """Return the list of the even numbers among F(0), ..., F(n), in one line.

    >>> even_fibs_short(10)
    [0, 2, 8, 34]
    """
    return [fib(k) for k in range(n + 1) if fib(k) % 2 == 0]


# ---------------------------------------------------------------------------
# A variation from SICP: records of a staff file
# ---------------------------------------------------------------------------

def name_of(record):
    """Return the name of a staff record."""
    return record[0]


def job_of(record):
    """Return the job of a staff record."""
    return record[1]


def salary_of(record):
    """Return the salary of a staff record."""
    return record[2]


def highest_salary(records, job):
    """Return the highest salary among the records with the given job, or 0.

    The pipeline: enumerate the records, filter by the job, map each record
    to its salary, and reduce with max.

    >>> staff = [("Ada", "programmer", 5200), ("Tom", "clerk", 3100),
    ...          ("Alan", "programmer", 5600), ("Eve", "manager", 6100)]
    >>> highest_salary(staff, "programmer")
    5600
    >>> highest_salary(staff, "pilot")
    0
    """
    def has_job(record):
        return job_of(record) == job

    return reduce_list(max, map_list(salary_of, filter_list(has_job, records)), 0)


def names_with_job(records, job):
    """Return the list of the names of the records with the given job.

    >>> staff = [("Ada", "programmer", 5200), ("Tom", "clerk", 3100),
    ...          ("Alan", "programmer", 5600)]
    >>> names_with_job(staff, "programmer")
    ['Ada', 'Alan']
    """
    return [name_of(record) for record in records if job_of(record) == job]


print("One computation, written three times")
print("  sum_odd_squares_loop(9)  =", sum_odd_squares_loop(9))
print("  sum_odd_squares(9)       =", sum_odd_squares(9))
print("  sum_odd_squares_short(9) =", sum_odd_squares_short(9))

print()
print("The stages of the pipeline, one at a time")
numbers = range(1, 10)
odd = filter_list(is_odd, numbers)
squares = map_list(square, odd)
print("  enumerate:", list(numbers))
print("  filter:   ", odd)
print("  map:      ", squares)
print("  reduce:   ", reduce_list(add, squares, 0))

print()
print("The same stages in another order give another program")
print("  even_fibs(15) =", even_fibs(15))
print("  even_fibs_short(15) =", even_fibs_short(15))
print("  the product of the squares of 1..5:",
      reduce_list(mul, map_list(square, range(1, 6)), 1))

print()
print("Python has the three functions built in")
print("  map and filter do not return lists: list() asks for their items")
print("  list(map(square, [1, 2, 3])) =", list(map(square, [1, 2, 3])))
print("  list(filter(is_odd, range(1, 10))) =", list(filter(is_odd, range(1, 10))))
print("  reduce(add, map(square, filter(is_odd, range(1, 10))), 0) =",
      reduce(add, map(square, filter(is_odd, range(1, 10))), 0))

print()
print("Records as tuples")
staff = [("Ada", "programmer", 5200), ("Tom", "clerk", 3100),
         ("Alan", "programmer", 5600), ("Eve", "manager", 6100)]
print("  the programmers:", names_with_job(staff, "programmer"))
print("  the highest salary of a programmer:", highest_salary(staff, "programmer"))
print("  the sum of all salaries:", reduce_list(add, map_list(salary_of, staff), 0))
