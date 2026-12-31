# Week 9 Practice - Problem 14 - Intermediate (about 18 minutes)
# Check the examples:  python3 -m doctest p14_the_code_of_every_symbol.py

"""
# The Code of Every Symbol

`encode_symbol` of the lecture finds the bits of one symbol. At every node
it asks which branch holds the symbol, and the answer takes a search
through the symbols of a branch. For a long message it is better to walk
through the tree once and to write down the code of every symbol on the
way.

The code trees of the lecture are given: `make_leaf`, `make_code_tree`,
`symbols`, `weight`, `left_branch`, `right_branch`, and `is_leaf`. Write
two functions above this barrier.

- `code_table(t)` returns the code of the tree `t` as an association list:
  the list of the pairs `(symbol, bits)` for all the leaves of `t`, from
  left to right. A step to the left branch is the bit `"0"`, and a step to
  the right branch is the bit `"1"`.
- `total_bits(t)` returns the number of bits of a message in which every
  symbol occurs as often as its weight says: the sum, over all the leaves,
  of the weight of the leaf times the number of bits of its symbol.

For the sample tree of the lecture the table is
`[("A", "0"), ("B", "10"), ("D", "110"), ("C", "111")]`, and the total is
4 * 1 + 2 * 2 + 1 * 3 + 1 * 3 = 14 bits.

Plan a helper function with a second parameter, which says how the walk
came from the root to the tree that the helper works on. If the whole tree
is one leaf, the code of its symbol is the empty string.

Some of the hidden tests replace the seven given functions by functions
that store a code tree in another way. The trees of the hidden tests have
at most 200 leaves, and no leaf is more than 60 steps below the root.

## Restrictions

- Respect the abstraction barrier: only `make_leaf`, `symbols`, `weight`,
  `make_code_tree`, `left_branch`, and `right_branch` may use `tree`, `label`,
  or `branches`.
"""


from sicp import tree, label, branches, is_leaf


def make_leaf(symbol, weight):
    """Return the leaf of a code tree for a symbol with the given weight."""
    return tree((symbol, weight))


def symbols(t):
    """Return the symbols of the code tree t, as a string."""
    return label(t)[0]


def weight(t):
    """Return the weight of the code tree t."""
    return label(t)[1]


def make_code_tree(left, right):
    """Return the code tree with the two given code trees as its branches."""
    both = symbols(left) + symbols(right)
    total = weight(left) + weight(right)
    return tree((both, total), [left, right])


def left_branch(t):
    """Return the left branch of the code tree t."""
    return branches(t)[0]


def right_branch(t):
    """Return the right branch of the code tree t."""
    return branches(t)[1]


def code_table(t):
    """Return the list of the pairs (symbol, bits) for the leaves of the code
    tree t, from left to right.

    >>> low = make_code_tree(make_leaf("D", 1), make_leaf("C", 1))
    >>> sample = make_code_tree(make_leaf("A", 4),
    ...                         make_code_tree(make_leaf("B", 2), low))
    >>> code_table(sample)
    [('A', '0'), ('B', '10'), ('D', '110'), ('C', '111')]
    >>> code_table(low)
    [('D', '0'), ('C', '1')]
    """
    "*** YOUR CODE HERE ***"


def total_bits(t):
    """Return the sum, over the leaves of the code tree t, of the weight
    times the number of bits of the symbol.

    >>> low = make_code_tree(make_leaf("D", 1), make_leaf("C", 1))
    >>> sample = make_code_tree(make_leaf("A", 4),
    ...                         make_code_tree(make_leaf("B", 2), low))
    >>> total_bits(sample)
    14
    >>> total_bits(low)
    2
    """
    "*** YOUR CODE HERE ***"


# Define your helper functions here.
