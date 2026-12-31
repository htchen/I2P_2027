# Week 9 Practice - Problem 9 - Standard (about 14 minutes)
# Check the examples:  python3 -m doctest p09_a_table_of_codes.py

"""
# A Table of Codes

A code gives every symbol a string of bits. This problem stores a code as
an association list: a list of pairs of a symbol and its string of bits.

```python
[("A", "0"), ("B", "10"), ("D", "110"), ("C", "111")]
```

A symbol is a string of one character. No symbol is in a table twice, and
every string of bits has at least one bit.

Write three functions.

- `encode_with(message, table)` returns the string of bits for the string
  `message`: the bits of its symbols, one after the other. Every symbol of
  the message is in the table.
- `is_prefix_code(table)` returns `True` if the table is a prefix code, and
  `False` otherwise. In a prefix code, the string of bits of a symbol is
  never the beginning of the string of another symbol. Two symbols with
  the same string of bits are therefore not a prefix code.
- `decode_with(bits, table)` returns the message that the string `bits`
  stands for. Here the table is a prefix code, and `bits` is what some
  message was encoded to. So the bits can be read in only one way: collect
  bits until they are the string of a symbol.

The table above is the code of the sample tree of the lecture, and with it
the bits `"0110010101110"` stand for `"ADABBCA"`.

The messages of the hidden tests have at most 400 symbols, and the tables
at most 30.

## Restrictions

- Do not use `dict`.
"""


# Define your helper functions here.


def encode_with(message, table):
    """Return the string of bits for the message in the code of the table.

    >>> sample = [("A", "0"), ("B", "10"), ("D", "110"), ("C", "111")]
    >>> encode_with("ADABBCA", sample)
    '0110010101110'
    >>> encode_with("", sample)
    ''
    """
    "*** YOUR CODE HERE ***"


def is_prefix_code(table):
    """Return True if no string of bits of the table is the beginning of the
    string of another symbol.

    >>> is_prefix_code([("A", "0"), ("B", "10"), ("D", "110"), ("C", "111")])
    True
    >>> is_prefix_code([("A", "0"), ("B", "01"), ("C", "11")])
    False
    """
    "*** YOUR CODE HERE ***"


def decode_with(bits, table):
    """Return the message that the string bits stands for in the prefix code
    of the table.

    >>> sample = [("A", "0"), ("B", "10"), ("D", "110"), ("C", "111")]
    >>> decode_with("0110010101110", sample)
    'ADABBCA'
    >>> decode_with("111", sample)
    'C'
    """
    "*** YOUR CODE HERE ***"
