# Week 13 Practice - Problem 14 - Intermediate (about 22 minutes)
# Check the examples:  python3 -m doctest p14_every_word.py

"""
# Every Word

`letters` is a string of one or more different characters: an alphabet.
Write `words(letters)`. It returns the stream of *all* the strings that
can be made of these characters. Shorter strings come first, so the stream
begins with the empty string. Strings of the same length stand in the
order of a dictionary whose alphabet is `letters`, read from left to
right. For `"ab"` the stream is

```text
"", "a", "b", "aa", "ab", "ba", "bb", "aaa", "aab", ...
```

Every string has a position in this stream, and the stream has no end. The
hidden tests read tens of thousands of words, so a word must not cost much
more work than the word before it.

One way to describe the stream is by itself: every word, with one more
character at its end, is a word that comes later.

The file gives you `take`, to look at the beginning of a stream.
"""


from sicp import stream, stream_first, stream_rest, empty_stream


def take(s, n):
    """Return the list of the first n items of the stream s, or of all its
    items if it has fewer than n. (Given.)"""
    items = []
    while n > 0 and s is not empty_stream:
        items.append(stream_first(s))
        n = n - 1
        if n > 0:
            s = stream_rest(s)
    return items


def words(letters):
    """Return the stream of all the strings of the characters of letters, the
    shorter ones first.

    >>> take(words("ab"), 9)
    ['', 'a', 'b', 'aa', 'ab', 'ba', 'bb', 'aaa', 'aab']
    >>> take(words("x"), 4)
    ['', 'x', 'xx', 'xxx']
    >>> take(words("01-"), 6)
    ['', '0', '1', '-', '00', '01']
    """
    "*** YOUR CODE HERE ***"
