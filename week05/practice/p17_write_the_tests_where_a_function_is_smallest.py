# Week 5 Practice - Problem 17 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p17_write_the_tests_where_a_function_is_smallest.py

"""
# Write the Tests: Where a Function Is Smallest

Somebody has written a function `where_smallest(f, a, b)`. It takes a
function `f` of one argument and two integers `a` and `b`, with `a` not
greater than `b`. For every integer from `a` to `b`, `f` returns an
integer. The function should return the integer from `a` to `b` for which
`f` returns the smallest value. If several integers give the smallest
value, the result is the smallest of these integers. The values of `f` may
be negative, and they may fall and rise several times between `a` and `b`.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(lambda x: (x - 3) * (x - 3), 0, 5, 3)` says: "for this function
and the integers from 0 to 5, the right result is 3". Write your tests in
the body of `my_tests`, at most 6 of them. As the first argument you may
use the given functions `square` and `opposite`, a `lambda` expression,
or a function that you define yourself.

The hidden tests try your tests on several versions of `where_smallest`.
All of them are wrong: each returns a wrong result for at least one
function and one range of integers. Your tests *catch* a wrong version if
one of them asks for a function and a range for which the version is
wrong. You earn points for every wrong version that your tests catch.

So do not ask which functions are typical. Ask where somebody who writes
this function could make a mistake. Think of the place in the range where
the smallest value stands, of a value that occurs more than once, and of
the shortest range. Then put your tests there.

- The first argument of `expect` is a function that returns an integer for
  every integer from `a` to `b`. The second and the third are the integers
  `a` and `b`, from -50 to 50, with `a` not greater than `b`. The fourth
  is the right result for the three. A test that expects a wrong result
  catches nothing and costs points: it would reject a function that is
  right.
- Only your first 6 tests count. Of two tests with the same `a`, the same
  `b`, and the same values of the function from `a` to `b`, only the first
  counts.
"""


def square(x):
    """Return the square of x. (Given.)"""
    return x * x


def opposite(x):
    """Return the opposite of x. (Given.)"""
    return -x


def expect(f, a, b, result):
    """Say that where_smallest(f, a, b) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(lambda x: (x - 3) * (x - 3), 0, 5, 3)
    from 0 to 5 the smallest value should be at 3
    >>> expect(lambda x: (x - 2) * (x - 2), 0, 9, 2)
    from 0 to 9 the smallest value should be at 2
    """
    print("from", a, "to", b, "the smallest value should be at", result)


def my_tests():
    """Test where_smallest: call expect once for each test, at most 6 times."""
    "*** YOUR CODE HERE ***"
