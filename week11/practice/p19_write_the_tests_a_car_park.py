# Week 11 Practice - Problem 19 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p19_write_the_tests_a_car_park.py

"""
# Write the Tests: A Car Park

Somebody has written a class `CarPark`. It should work as follows.

- `CarPark(places)` makes an empty car park with that many places. The
  places are numbered from 1.
- `park.enter(car)` lets a car in. The car gets the free place with the
  lowest number, and the method returns that number. If no place is free,
  or if the car is in the car park already, the method returns 0 and
  nothing changes.
- `park.leave(car)` lets a car out. Its place becomes free, and the method
  returns the number of that place. If the car is not in the car park, the
  method returns 0 and nothing changes.
- `park.free()` returns the number of free places.

A car is a string, such as `"a"`. Every car park has cars of its own.

You do not see this class, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. Its first argument is
a *script*, a list of steps. Its second argument is a list of the right
results, one for each step. The call
`expect([("new", 3), ("enter", "a"), ("enter", "b")], [None, 1, 2])` says:
"make a car park with 3 places, let the car a in, and let the car b in;
the right results are `None`, 1, and 2". A step is one of these tuples.

- `("new", places)` makes a new car park. Its result is `None`. Every
  script begins with this step.
- `("enter", car)`, `("leave", car)`, and `("free",)` call a method of the
  car park that was made last. Mind the comma in `("free",)`.

A script may hold more steps `("new", places)`. Each of them makes another
car park, and the steps that follow are calls of that car park.

Write your tests in the body of `my_tests`, at most 7 of them.

The hidden tests try your tests on several versions of `CarPark`. All of
them are wrong: each returns a wrong result, or stops with an error, for
at least one script. Your tests *catch* a wrong version if one of them is
a script for which the version is wrong. You earn points for every wrong
version that your tests catch.

So do not ask which scripts are typical. Ask where somebody who writes
this class could make a mistake. Every sentence of the description
promises something: what a method returns when nothing changes, which
place a car gets after other cars have left, and that a car park has cars
of its own. Then put your tests there.

- A script has at most 6 steps, and `places` is an integer from 1 to 9.
  The second argument of `expect` is a list with one result for each step.
  A test that expects a wrong result catches nothing and costs points: it
  would reject a class that is right.
- Only your first 7 tests count. Of two tests with the same script, only
  the first counts.
"""


def expect(script, results):
    """Say that the steps of script should return results. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect([("new", 3), ("enter", "a"), ("enter", "b")], [None, 1, 2])
    [('new', 3), ('enter', 'a'), ('enter', 'b')] should give [None, 1, 2]
    >>> expect([("new", 3), ("enter", "a"), ("free",)], [None, 1, 2])
    [('new', 3), ('enter', 'a'), ('free',)] should give [None, 1, 2]
    """
    print(script, "should give", results)


def my_tests():
    """Test CarPark: call expect once for each test, at most 7 times."""
    "*** YOUR CODE HERE ***"
