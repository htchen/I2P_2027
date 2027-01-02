# Week 8 Practice - Problem 17 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p17_write_the_tests_the_nearest_leaf.py

"""
# Write the Tests: The Nearest Leaf

Somebody has written a function `nearest_leaf(t)`. It takes a tree and
should return the number of steps from the root down to the nearest leaf.
One step leads from a node to one of its branches. A tree that is a single
leaf gives 0.

You do not see this function, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. The call
`expect(tree(1, [tree(2), tree(3)]), 1)` says: "for this tree, the right
result is 1". Write your tests in the body of `my_tests`, at most 5 of them.

The hidden tests try your tests on several versions of `nearest_leaf`. All
of them are wrong: each returns a wrong result, or stops with an error, for
at least one tree. Your tests *catch* a wrong version if one of them asks
for a tree for which the version is wrong. You earn points for every wrong
version that your tests catch.

So do not ask which trees are typical. Ask where somebody who writes this
function could make a mistake. Think of the number of branches of a node,
of the branch below which the nearest leaf hangs, and of how far down it
hangs. Then put your tests there.

- The first argument of `expect` is a tree with at most 8 nodes, and the
  second is the right result for that tree. The labels do not matter. A
  test that expects a wrong result catches nothing and costs points: it
  would reject a function that is right.
- Only your first 5 tests count. Two trees have the same shape if they
  differ in their labels only. Of two tests for trees of the same shape,
  only the first counts.
"""


from sicp import tree


def expect(t, result):
    """Say that nearest_leaf(t) should return result. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect(tree(1, [tree(2), tree(3)]), 1)
    tree(1, [tree(2), tree(3)]) should give 1
    >>> expect(tree(1, [tree(2), tree(3), tree(4)]), 1)
    tree(1, [tree(2), tree(3), tree(4)]) should give 1
    """
    print(t, "should give", result)


def my_tests():
    """Test nearest_leaf: call expect once for each test, at most 5 times."""
    "*** YOUR CODE HERE ***"
