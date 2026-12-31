# Week 7 Practice - Problem 9 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p09_abbreviations.py

"""
# Abbreviations

A long word is sometimes shortened to its first letter, the number of
letters that are left out, and its last letter: "internationalization"
becomes "i18n", because 18 letters stand between the "i" and the "n".

- `short_form(word)` returns this short form of the string `word`, which has
  at least 3 characters.
- `abbreviate(text, limit)` returns the string `text` in which every word
  with more than `limit` characters is replaced by its short form. The other
  words stay as they are. `limit` is at least 2.

A word is a run of characters without a space. The words of `text` are
separated by one or more spaces, and `text` may begin or end with spaces. In
the result the words are separated by exactly one space, and there is no
space at either end.
"""


def short_form(word):
    """Return the first character of word, the number of characters between the
    first and the last one, and the last character, as one string.

    >>> short_form("internationalization")
    'i18n'
    >>> short_form("localization")
    'l10n'
    >>> short_form("cat")
    'c1t'
    """
    "*** YOUR CODE HERE ***"


def abbreviate(text, limit):
    """Return text with every word of more than limit characters in its short form.

    >>> abbreviate("internationalization and localization of software", 10)
    'i18n and l10n of software'
    >>> abbreviate("to be or not to be", 2)
    'to be or n1t to be'
    >>> abbreviate("   a   list of    words ", 3)
    'a l2t of w3s'
    """
    "*** YOUR CODE HERE ***"
