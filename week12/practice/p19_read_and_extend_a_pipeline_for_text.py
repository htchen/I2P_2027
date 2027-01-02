# Week 12 Practice - Problem 19 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p19_read_and_extend_a_pipeline_for_text.py

"""
# Read and Extend: A Pipeline for Text

The program below lays out a text. It takes a series of strings, finds the
words and the paragraphs in them, fills lines of a given width with the
words, and sets the lines in one of four styles, or side by side with
other lines. Every stage is a generator that asks the stage before it for
what it needs, so the series of strings may be an iterator, and it may
have no end.

One stage in the middle is missing: `lines_of(texts, width)`, which fills
the lines. Read the program, and write that stage. The stages before it
decide what it receives, and the stages after it use what it yields.

- `lines_of` takes its tokens from `pieces(texts, width)`. Every token
  that is not `BREAK` is a word here.
- It yields the lines, as strings. A line holds as many of the next words
  as fit into `width` characters. One space stands between two words of a
  line, and no space stands at the beginning or at the end of a line.
- Where a paragraph ends, its last line ends too. Before the first line
  of the next paragraph, the generator yields one empty string.
- The generator is lazy: to know that a line is complete, it needs one
  token after the line at most. Let `n` be the number of words in the
  strings that it has yielded so far, and one more for each empty string
  among them. Then it has asked for no more than `n + 1` tokens.

`texts` is an iterable of strings that hold letters, digits, and spaces,
and nothing else. `width` is an integer that is at least 1. Some hidden
tests put another generator in the place of `pieces`. It yields tokens of
the same kind, and the tests count the tokens that it hands over.

## Restrictions

- Your solution must use `pieces`.
- Do not import anything.
"""


BREAK = ""     # the token between two paragraphs; no word is empty


def tokens(texts):
    """Yield the words of the strings of texts, and BREAK between two
    paragraphs. A string without a word ends a paragraph. (Given.)"""
    begun = False
    ended = False
    for text in texts:
        words = text.split()
        if not words:
            ended = begun
        for word in words:
            if ended:
                yield BREAK
                ended = False
            yield word
            begun = True


def pieces(texts, width):
    """Yield the tokens of texts. A word of more than width characters is
    cut into pieces of width characters and a rest. (Given.)"""
    for token in tokens(texts):
        while len(token) > width:
            yield token[:width]
            token = token[width:]
        yield token


def lines_of(texts, width):
    """Yield the lines of the text: strings of at most width characters.

    >>> list(lines_of(["to be or not to be"], 8))
    ['to be or', 'not to', 'be']
    >>> list(lines_of(["to be or", "", "not to be"], 7))
    ['to be', 'or', '', 'not to', 'be']
    >>> list(layout(["to be or not to be"], 8, "right"))
    ['to be or', '  not to', '      be']
    >>> list(layout(["to be or not to be"], 9, "full"))
    ['to  be or', 'not to be']
    >>> list(beside(lines_of(["to be"], 5), lines_of(["or not to be"], 6), 5))
    ['to be | or not', '      | to be']
    """
    "*** YOUR CODE HERE ***"


def stretched(words, width):
    """Return a line of width characters that holds the words. The spaces
    are shared out between the words, and the gaps on the left get those
    that are left over. (Given.)"""
    gaps = len(words) - 1
    spaces = width - sum([len(word) for word in words])
    line = words[0]
    for k in range(1, len(words)):
        if k <= spaces % gaps:
            line = line + " "
        line = line + " " * (spaces // gaps) + words[k]
    return line


def justified(lines, width):
    """Yield the lines, each stretched to width characters. An empty line,
    a line of one word, and the last line of a paragraph stay as they are.
    (Given.)"""
    done = ["no line is left"]
    reader = iter(lines)
    line = next(reader, done)
    while line is not done:
        after = next(reader, done)
        words = line.split()
        if after is done or after == "" or len(words) < 2:
            yield line
        else:
            yield stretched(words, width)
        line = after


def shifted(line, spaces):
    """Return the line with spaces in front of it. An empty line stays
    empty. (Given.)"""
    if line == "":
        return line
    return " " * spaces + line


def layout(texts, width, style):
    """Yield the lines of the text in one of the styles "left", "full",
    "centre", and "right". (Given.)"""
    lines = lines_of(texts, width)
    if style == "full":
        lines = justified(lines, width)
    for line in lines:
        if style == "centre":
            yield shifted(line, (width - len(line)) // 2)
        elif style == "right":
            yield shifted(line, width - len(line))
        else:
            yield line


def beside(left, right, width):
    """Yield the lines of left and the lines of right side by side. A line
    of left is filled with spaces to width characters; then come a bar and
    the line of right. (Given.)"""
    done = ["no line is left"]
    left, right = iter(left), iter(right)
    a, b = next(left, done), next(right, done)
    while a is not done or b is not done:
        if a is done:
            a = ""
        if b is done:
            b = ""
        yield a + " " * (width - len(a)) + " | " + b
        a, b = next(left, done), next(right, done)
