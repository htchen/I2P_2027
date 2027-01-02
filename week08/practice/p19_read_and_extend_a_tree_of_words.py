# Week 8 Practice - Problem 19 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p19_read_and_extend_a_tree_of_words.py

"""
# Read and Extend: A Tree of Words

The program below keeps a set of words in a tree. Every node of the tree
has a letter, and the letters on the way from the root down to a node
spell the beginning of a word. A node is marked if a word ends there. The
program makes such trees, answers questions about their words, and
displays them.

Read the program. Then add one function to it, `matches(t, pattern)`,
which belongs to the questions about a word tree. It returns a list of the
words of the word tree `t` that fit the pattern, in alphabetical order.

A pattern is a string of small letters and question marks. A word fits a
pattern if it has as many letters as the pattern has characters, and if
it has the letter of the pattern at every place where the pattern has a
letter. So `"cat"` and `"cut"` fit the pattern `"c?t"`, but `"cart"`,
`"at"`, and `"bat"` do not.

- `t` is a word tree that the given functions have made from words of one
  small letter or more. It has at most 150 nodes, and no word has more than
  5 letters.
- A pattern has at most 6 characters, and at most 2 of them are question
  marks. It may be the empty string.
- Write `matches` with the given functions, and do not change them. The
  hidden tests use them together with `matches`. Some of these tests
  replace `node`, `letter`, `ends_word`, and `below` by another
  representation of a node.

## Restrictions

- Respect the abstraction barrier: only `node`, `letter`, `ends_word`, and
  `below` may use `tree`, `label`, `branches`, or `is_leaf`.
"""


from sicp import tree, label, branches


# A node of a word tree: a letter, a mark, and the nodes below it. The root
# has the letter "".

def node(ch, ends, nodes):
    """Return the node with the letter ch and with the list nodes below it. A word
    ends at this node if ends is True. (Given.)"""
    return tree((ch, ends), nodes)


def letter(t):
    """Return the letter of the node t. (Given.)"""
    return label(t)[0]


def ends_word(t):
    """Return whether a word ends at the node t. (Given.)"""
    return label(t)[1]


def below(t):
    """Return the list of the nodes below t, in the order of their letters. (Given.)"""
    return branches(t)


# Making a word tree. Small letters are compared in the order of the alphabet:
# "a" < "b" is True.

def empty():
    """Return the word tree without words. (Given.)"""
    return node("", False, [])


def with_word(t, word):
    """Return the word tree with the words of t and with word. (Given.)"""
    if word == "":
        return node(letter(t), True, below(t))
    before = [b for b in below(t) if letter(b) < word[0]]
    same = [b for b in below(t) if letter(b) == word[0]]
    after = [b for b in below(t) if letter(b) > word[0]]
    if same == []:
        same = [node(word[0], False, [])]
    return node(letter(t), ends_word(t),
                before + [with_word(same[0], word[1:])] + after)


def word_tree(items):
    """Return the word tree with the words of the list items. (Given.)"""
    t = empty()
    for word in items:
        t = with_word(t, word)
    return t


def merged(s, t):
    """Return the word tree with the words of s and the words of t. (Given.)"""
    for word in all_words(t):
        s = with_word(s, word)
    return s


def without_word(t, word):
    """Return the word tree with the words of t, but without word. (Given.)"""
    return word_tree([w for w in all_words(t) if w != word])


# Questions about a word tree.

def holds(t, word):
    """Return whether word is one of the words of t. (Given.)"""
    if word == "":
        return ends_word(t)
    return any([holds(b, word[1:]) for b in below(t) if letter(b) == word[0]])


def all_words(t):
    """Return a list of the words of t in alphabetical order. Each of them begins
    with the letter of t. (Given.)"""
    found = [letter(t) + w for b in below(t) for w in all_words(b)]
    if ends_word(t):
        return [letter(t)] + found
    return found


def count_words(t):
    """Return the number of words of t. (Given.)"""
    return len(all_words(t))


def longest(t):
    """Return the number of letters of the longest word of t, or 0 if t has no
    words. (Given.)"""
    return max([0] + [len(w) for w in all_words(t)])


def size(t):
    """Return the number of nodes of t. (Given.)"""
    return 1 + sum([size(b) for b in below(t)])


def reached(t, start):
    """Return a list of the node to which the letters of start lead from t: one
    node, or none. (Given.)"""
    if start == "":
        return [t]
    chosen = [b for b in below(t) if letter(b) == start[0]]
    return [n for b in chosen for n in reached(b, start[1:])]


def completions(t, start):
    """Return a list of the words of t that begin with start. (Given.)"""
    return [start[:-1] + w for n in reached(t, start) for w in all_words(n)]


def common(s, t):
    """Return the word tree with the words that s and t both hold. (Given.)"""
    return word_tree([w for w in all_words(s) if holds(t, w)])


def matches(t, pattern):
    """Return a list of the words of the word tree t that fit the pattern, in
    alphabetical order. A question mark in the pattern stands for any letter.

    >>> t = word_tree(["cat", "cot", "cart", "dog", "cut", "do"])
    >>> matches(t, "c?t")
    ['cat', 'cot', 'cut']
    >>> matches(t, "d?")
    ['do']
    >>> matches(t, "?o?")
    ['cot', 'dog']
    """
    "*** YOUR CODE HERE ***"


# The display of a word tree.

def print_words(t, indent=0):
    """Display the letters below t, one on a line, each two spaces further to the
    right than the letter above it. A star marks the end of a word. (Given.)"""
    for b in below(t):
        if ends_word(b):
            print("  " * indent + letter(b) + "*")
        else:
            print("  " * indent + letter(b))
        print_words(b, indent + 1)
