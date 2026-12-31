"""Week 9 example: Huffman codes from beginning to end.

The program counts the symbols of a message, builds the code tree by
Huffman's method, encodes the message, and decodes it again. Then it
compares the length of the result with a code of fixed length.

A node of a code tree is a tree of Week 8 whose label is a tuple: the
symbols below the node, as a string, and their weight.

Run this file:    python3 huffman.py
The file sicp.py must be in the same folder.

Before you run it: the message "ABRACADABRA" has 11 symbols, and five
different ones. How many bits does a code of fixed length need for it?
"""

from sicp import tree, label, branches, is_leaf


# Code trees.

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
    """Return the code tree with the two given code trees as its branches.

    >>> t = make_code_tree(make_leaf("A", 4), make_leaf("B", 2))
    >>> symbols(t), weight(t)
    ('AB', 6)
    """
    both = symbols(left) + symbols(right)
    total = weight(left) + weight(right)
    return tree((both, total), [left, right])


def left_branch(t):
    """Return the left branch of the code tree t."""
    return branches(t)[0]


def right_branch(t):
    """Return the right branch of the code tree t."""
    return branches(t)[1]


# Decoding and encoding.

def choose_branch(bit, t):
    """Return the branch of the code tree t that the bit leads to."""
    if bit == "0":
        return left_branch(t)
    return right_branch(t)


def decode(bits, t):
    """Return the message that the string bits stands for in the code tree t.

    >>> t = make_code_tree(make_leaf("A", 4),
    ...                    make_code_tree(make_leaf("B", 2), make_leaf("C", 1)))
    >>> decode("010110", t)
    'ABCA'
    """
    message = ""
    node = t
    for bit in bits:
        node = choose_branch(bit, node)
        if is_leaf(node):
            message = message + symbols(node)
            node = t
    return message


def encode_symbol(symbol, t):
    """Return the bits of one symbol in the code tree t.

    >>> t = make_code_tree(make_leaf("A", 4),
    ...                    make_code_tree(make_leaf("B", 2), make_leaf("C", 1)))
    >>> encode_symbol("A", t), encode_symbol("C", t)
    ('0', '11')
    """
    if is_leaf(t):
        return ""
    if symbol in symbols(left_branch(t)):
        return "0" + encode_symbol(symbol, left_branch(t))
    return "1" + encode_symbol(symbol, right_branch(t))


def encode(message, t):
    """Return the string of bits for the message in the code tree t."""
    return "".join([encode_symbol(symbol, t) for symbol in message])


# Building the tree.

def adjoin_tree(t, trees):
    """Return the list trees, which is ordered by weight, with the tree t
    in its place."""
    i = 0
    while i < len(trees) and weight(trees[i]) <= weight(t):
        i = i + 1
    return trees[:i] + [t] + trees[i:]


def leaf_set(pairs):
    """Return the list of the leaves for the pairs (symbol, count), ordered
    by weight."""
    trees = []
    for symbol, count in pairs:
        trees = adjoin_tree(make_leaf(symbol, count), trees)
    return trees


def huffman_tree(pairs):
    """Return a Huffman tree for the pairs (symbol, count).

    >>> t = huffman_tree([("A", 4), ("B", 2), ("C", 1)])
    >>> symbols(t), weight(t)
    ('CBA', 7)
    """
    trees = leaf_set(pairs)
    while len(trees) > 1:
        merged = make_code_tree(trees[0], trees[1])
        trees = adjoin_tree(merged, trees[2:])
    return trees[0]


def frequencies(message):
    """Return the pairs (symbol, count) for the symbols of the string message.

    >>> frequencies("ABRACADABRA")
    [('A', 5), ('B', 2), ('R', 2), ('C', 1), ('D', 1)]
    """
    different = []
    for symbol in message:
        if symbol not in different:
            different = different + [symbol]
    return [(symbol, message.count(symbol)) for symbol in different]


# Looking at the result.

def print_tree(t, indent=0):
    """Print the code tree t, one node on a line; branches are indented.
    The symbols of a node stand in brackets, so that a space can be seen."""
    print("  " * indent + "  [" + symbols(t) + "]", weight(t))
    for b in branches(t):
        print_tree(b, indent + 1)


def bits_of_fixed_length(message):
    """Return the number of bits that a code of fixed length needs for the
    message: every symbol gets as many bits as are needed to tell the
    different symbols apart.

    >>> bits_of_fixed_length("ABRACADABRA")
    33
    >>> bits_of_fixed_length("AAAA")
    4
    """
    kinds = len(frequencies(message))
    width = 1
    while 2 ** width < kinds:
        width = width + 1
    return width * len(message)


def report(message):
    """Encode the message with a Huffman tree of its own, and print what
    happens."""
    counts = frequencies(message)
    t = huffman_tree(counts)
    bits = encode(message, t)
    print("  the message:", message)
    print("  the counts:", counts)
    print("  the tree:")
    print_tree(t, 1)
    print("  the codes:", [(s, encode_symbol(s, t)) for s, count in counts])
    print("  the bits:", bits)
    print("  decoded again:", decode(bits, t))
    print("  bits with this code:", len(bits),
          "  with a code of fixed length:", bits_of_fixed_length(message))


print("A short message")
report("ABRACADABRA")

print()
print("A sentence; the space is a symbol like any other")
report("she sells sea shells")

print()
print("Weights that double: the tree is a chain, and the rarest symbol")
print("gets the longest code")
doubling = huffman_tree([("A", 1), ("B", 2), ("C", 4), ("D", 8), ("E", 16)])
print_tree(doubling)
print("  the codes:", [(s, encode_symbol(s, doubling)) for s in "EDCBA"])

print()
print("Equal weights: every code has the same length")
equal = huffman_tree([(s, 1) for s in "ABCDEFGH"])
print("  the codes:", [(s, encode_symbol(s, equal)) for s in "ABCDEFGH"])
