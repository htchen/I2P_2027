# Week 14 Practice - Problem 10 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_the_last_token.py

"""
# Find and Fix: The Last Token

The reader of the lecture needs spaces between its tokens: it reads
`2+3` as one word. `tokens(text)` is supposed to do better. It reads the
text character by character and returns the list of its tokens. The text
is made of digits, of spaces, and of the characters `+`, `-`, `*`, `/`,
`(`, `)`. A row of digits gives one token, an `int`. Each of the other
six characters is a token of its own, a string. Spaces are no tokens,
and they are needed nowhere, but a space ends a number: `"1 2"` has two
tokens.

```python
def tokens(text):
    result = []
    number = ""
    for c in text:
        if c in "0123456789":
            number = number + c
        else:
            if number != "":
                result.append(int(number))
                number = ""
            if c != " ":
                result.append(c)
    return result
```

The function has a bug. Do two things.

1. Bind the name `counterexample` to a string of at most 8 characters,
   made of the characters above, for which `tokens` returns the wrong
   list. For many texts the function is right, so choose with care.
2. Write `fixed_tokens(text)`, which returns the correct list for every
   text of these characters.

## Restrictions

- Do not import anything.
"""


counterexample = "(12+3)*4"


def fixed_tokens(text):
    """Return the list of the tokens of the string text.

    >>> fixed_tokens("12+(3*45)")
    [12, '+', '(', 3, '*', 45, ')']
    >>> fixed_tokens("  7 -  10 ")
    [7, '-', 10]
    >>> fixed_tokens("2*31")
    [2, '*', 31]
    """
    "*** YOUR CODE HERE ***"
