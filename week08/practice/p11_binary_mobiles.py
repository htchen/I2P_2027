# Week 8 Practice - Problem 11 - Intermediate (about 18 minutes)
# Check the examples:  python3 -m doctest p11_binary_mobiles.py

"""
# Binary Mobiles

A *binary mobile* has two branches, a left one and a right one. A branch is
a rod of a certain length, and from its end hangs either a weight, which is
a number, or another mobile.

The data type is given below. `mobile(left, right)` builds a mobile from
two branches, and `left_branch` and `right_branch` return them.
`branch(length, structure)` builds a branch, and `branch_length` and
`branch_structure` return its parts; the structure is a weight or a
mobile. `is_mobile(structure)` tells the two kinds of structure apart.

Write two functions above this barrier. The lengths and the weights are
positive integers.

- `total_weight(m)` returns the sum of all the weights that hang in the
  mobile `m`, however deep.
- `is_balanced(m)` returns `True` if the mobile `m` is balanced, and
  `False` otherwise. A mobile is balanced if its two branches pull with the
  same force, and every mobile that hangs in it is balanced as well. The
  force of a branch is its length times the total weight that hangs from
  it.

Plan before you write: both functions need to know what hangs from a
branch, and that is a weight or a mobile.

Some of the hidden tests replace the seven given functions by functions
that store mobiles and branches in another way, and then call your two
functions. The mobiles of the hidden tests have at most 300 weights, and no
weight hangs more than 60 mobiles deep.

## Restrictions

- Respect the abstraction barrier: only `mobile`, `left_branch`,
  `right_branch`, `branch`, `branch_length`, `branch_structure`, and
  `is_mobile` may use `pair`, `first`, `rest`, or `is_pair`.
"""


from sicp import pair, first, rest, is_pair


def mobile(left, right):
    """Return the mobile with the branches left and right."""
    return pair(left, right)


def left_branch(m):
    """Return the left branch of the mobile m."""
    return first(m)


def right_branch(m):
    """Return the right branch of the mobile m."""
    return rest(m)


def branch(length, structure):
    """Return a branch of the given length, from which the structure hangs.
    The structure is a weight or a mobile."""
    return pair(length, structure)


def branch_length(b):
    """Return the length of the branch b."""
    return first(b)


def branch_structure(b):
    """Return what hangs from the branch b: a weight or a mobile."""
    return rest(b)


def is_mobile(structure):
    """Return True if the structure is a mobile, and False if it is a weight."""
    return is_pair(structure)


def total_weight(m):
    """Return the sum of all the weights that hang in the mobile m.

    >>> small = mobile(branch(2, 3), branch(3, 2))
    >>> total_weight(small)
    5
    >>> total_weight(mobile(branch(4, small), branch(2, 10)))
    15
    """
    "*** YOUR CODE HERE ***"


def is_balanced(m):
    """Return True if the mobile m is balanced.

    >>> small = mobile(branch(2, 3), branch(3, 2))
    >>> is_balanced(small)
    True
    >>> is_balanced(mobile(branch(4, small), branch(2, 10)))
    True
    >>> is_balanced(mobile(branch(1, small), branch(1, 6)))
    False
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
