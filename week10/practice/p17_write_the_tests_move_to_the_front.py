# Week 10 Practice - Problem 17 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p17_write_the_tests_move_to_the_front.py

"""
# Write the Tests: Move to the Front

Somebody has written a function `move_to_front(items, x)`. It takes a list
of integers and an integer `x`, and it should move `x` to the front of
the list. The function changes the list `items` itself and returns
`None`. The other items keep their order. If `x` stands in the list more
than once, only the first `x` moves. If `x` is not in the list, the list
stays as it is. You do not see this function, and you do not write it.
You write the tests that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect([3, 1, 2], 1, [1, 3, 2])` says: "after the call
`move_to_front(items, 1)`, a list `items` that was `[3, 1, 2]` is
`[1, 3, 2]`". Write your tests in the body of `my_tests`, at most 7 of
them.

The hidden tests try your tests on several versions of `move_to_front`.
All of them are wrong: for at least one list and one integer, each leaves
a wrong list behind or stops with an error. Every version works on a copy
of your list. Your tests *catch* a wrong version if one of them asks for
arguments at which the version is wrong. You earn points for every wrong
version that your tests catch.

So do not ask which arguments are typical. Ask where somebody who writes
this function could make a mistake, and put your tests there. Think of
the places at which `x` can stand, of how often it can stand in the list,
and of the lists that the function must be able to take.

- The first argument of `expect` is a list of at most 6 integers, which
  may be empty. The second is an integer, and the third is the list after
  the call. A test that expects a wrong list catches nothing and costs
  points: it would reject a function that is right.
- Only your first 7 tests count. Of two tests with the same list and the
  same integer, only the first counts.
"""


def expect(items, x, result):
    """Say that move_to_front(items, x) should turn the list items into result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect([3, 1, 2], 1, [1, 3, 2])
    [3, 1, 2] with 1 moved to the front should be [1, 3, 2]
    >>> expect([5, 8, 6, 9], 8, [8, 5, 6, 9])
    [5, 8, 6, 9] with 8 moved to the front should be [8, 5, 6, 9]
    """
    print(items, "with", x, "moved to the front should be", result)


def my_tests():
    """Test move_to_front: call expect once for each test, at most 7 times."""
    "*** YOUR CODE HERE ***"
