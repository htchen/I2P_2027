# Week 14 Practice - Problem 15 - Challenging (about 35 minutes)
# Check the examples:  python3 -m doctest p15_reading_the_usual_notation.py

"""
# Reading the Usual Notation

`read` of the lecture reads the notation of Lisp, in which the
parentheses show the tree of an expression. In the usual notation of
arithmetic the tree has to be worked out from rules: `*` and `/` come
before `+` and `-`, and operators of the same strength are applied from
left to right.

Write `read_infix(text)`, which reads an expression in the usual notation
and returns it as an expression of the calculator of the lecture, in
nested tuples.

The text is made of digits, of spaces, and of the characters `+`, `-`,
`*`, `/`, `(`, `)`. A number is a row of digits. Spaces may stand between
the tokens, and they are needed nowhere: `2*(3+4)` and `2 * ( 3 + 4 )`
show the same expression.

The rules of the notation, from the weakest to the strongest:

    expression:   term,     then any number of times:   + term     or   - term
    term:         factor,   then any number of times:   * factor   or   / factor
    factor:       a number,   or   - factor,   or   ( expression )

What the function returns:

- A number gives an `int`.
- `a + b` gives the tuple `("+", A, B)`, where `A` and `B` are what `a`
  and `b` give. The same holds for `-`, `*`, and `/`. A row is built from
  the left: `a - b - c` gives `("-", ("-", A, B), C)`.
- A minus sign in front of a factor, as in `-5` and in `-(1 + 2)`, gives a
  tuple with one operand: `("-", F)`.
- Parentheses give no tuple of their own: `(7)` gives `7`.

A text that is no expression by these rules gets a `ValueError`, with a
message of your choice. Examples are `"1 +"`, `"(1 + 2"`, `"1 2"`,
`"2 * / 3"`, `")"`, the text without tokens, and every text with a
character that the notation does not have.

A text may be a row of a few thousand terms, so write each "any number
of times" as a loop. In the tests, parentheses are nested at most 50
deep.

A suggestion: write a tokenizer first, and then one function for each of
the three rules. Each of the three takes its tokens from the front of a
list, as `read_from` of the lecture does.
"""


# Define your helper functions here.


def read_infix(text):
    """Return the expression that the string text shows in the usual notation.

    >>> read_infix("1 + 2 * 3")
    ('+', 1, ('*', 2, 3))
    >>> read_infix("(1 + 2) * 3")
    ('*', ('+', 1, 2), 3)
    >>> read_infix("10 - 4 - 1")
    ('-', ('-', 10, 4), 1)
    >>> read_infix("-(2 + 3) * 4")
    ('*', ('-', ('+', 2, 3)), 4)
    >>> read_infix("2*-3")
    ('*', 2, ('-', 3))
    >>> read_infix("1 +")
    Traceback (most recent call last):
        ...
    ValueError: unexpected end of input
    """
    "*** YOUR CODE HERE ***"
