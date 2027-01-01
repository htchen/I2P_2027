# Week 11 Practice - Problem 13 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p13_a_tree_of_prefixes.py

"""
# A Tree of Prefixes

A collection of words can be kept in a tree in which every node stands
for the letters on the way from the root to it. Words with the same
beginning share the nodes of that beginning. Here is the tree for the
words `to`, `tea`, `ten`, and `in`. A star marks a node at which a word
ends.

```
(root)
├── t
│   ├── o *
│   └── e
│       ├── a *
│       └── n *
└── i
    └── n *
```

The class `Node` below is one node of such a tree. Its attribute
`children` is a dictionary from a letter to the node below it, and its
attribute `is_word` tells whether a word ends at the node. Write the
methods of the class `PrefixTree`, whose attribute `root` is the root of
the tree.

- `tree.add(word)` adds a word, a string of letters. It makes the nodes
  that the word needs and that are not there yet. Adding a word again
  changes nothing.
- `tree.contains(word)` returns `True` if the word was added. The
  beginning of a word is not a word, unless it was added itself.
- `tree.count_starting_with(prefix)` returns the number of words of the
  tree that begin with the prefix. A word begins with itself, and every
  word begins with the empty string.
- `tree.words()` returns a list of all the words of the tree in
  alphabetical order.

The empty string is a word that can be added too: it ends at the root.
Keep the words in the nodes of the tree and nowhere else. `contains` and
`count_starting_with` must not add nodes to the tree. Do not change
`Node`.
"""


class Node:
    """A node of the tree: the nodes below it, and whether a word ends here."""

    def __init__(self):
        self.children = {}
        self.is_word = False


# Define your helper functions here.


class PrefixTree:
    """A collection of words, kept as a tree of their beginnings.

    >>> tree = PrefixTree()
    >>> for word in ["to", "tea", "ten", "in"]:
    ...     tree.add(word)
    >>> tree.contains("tea"), tree.contains("te"), tree.contains("team")
    (True, False, False)
    >>> tree.count_starting_with("te"), tree.count_starting_with("x")
    (2, 0)
    >>> tree.count_starting_with("")
    4
    >>> tree.words()
    ['in', 'tea', 'ten', 'to']
    >>> sorted(tree.root.children), sorted(tree.root.children["t"].children)
    (['i', 't'], ['e', 'o'])
    """

    def __init__(self):
        self.root = Node()

    def add(self, word):
        """Add the word to the tree."""
        "*** YOUR CODE HERE ***"

    def contains(self, word):
        """Return True if the word was added to the tree."""
        "*** YOUR CODE HERE ***"

    def count_starting_with(self, prefix):
        """Return the number of words of the tree that begin with the prefix."""
        "*** YOUR CODE HERE ***"

    def words(self):
        """Return a list of all the words in alphabetical order."""
        "*** YOUR CODE HERE ***"
