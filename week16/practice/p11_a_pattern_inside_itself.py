# Week 16 Practice - Problem 11 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p11_a_pattern_inside_itself.py

"""
# A Pattern Inside Itself

The triangle and the carpet of the lecture follow one plan. Take a small
pattern, and put a copy of the whole picture into every place of the
pattern that is marked. Then do the same with the result.

Write `fractal(pattern, n)`. `pattern` is a list of strings of the same
length, the rows of the pattern. A character that is not a space marks a
place. `n` is an integer that is not negative.

- `fractal(pattern, 0)` is the picture of one character, `picture("#")`.
- For `n` > 0, let `small` be `fractal(pattern, n - 1)`. The result has
  one part for every character of the pattern, in the arrangement of the
  pattern: the picture `small` for a place that is marked, and a blank
  picture of the size of `small` for a space.

The pattern `["###", "# #", "###"]` gives the carpet of the lecture, and
`["# ", "##"]` gives a triangle:

```text
fractal(["# ", "##"], 1)     fractal(["# ", "##"], 2)     fractal(["# ", "##"], 3)

#                            #                            #
##                           ##                           ##
                             # #                          # #
                             ####                         ####
                                                          #   #
                                                          ##  ##
                                                          # # # #
                                                          ########
```

The file gives you the pictures of the first hour of the lecture. Stay
above their barrier: make and combine pictures with `picture`, `blank`,
`width`, `height`, `beside`, and `above`, and do not look inside a
picture. The pattern is not a picture. It is a list of strings, and you
may go through it as you like.

The hidden tests also run your function with the second representation
of the lecture, in which a picture is a rule. There a picture can be
larger than any memory: the tests go up to `n` = 30. So call
`fractal(pattern, n - 1)` once, and name its value.
"""


def picture(*lines):
    """Return the picture with these lines, from top to bottom. (Given.)"""
    longest = max([len(line) for line in lines])
    return tuple([line + " " * (longest - len(line)) for line in lines])


def blank(w, h):
    """Return a picture of w columns and h rows that shows nothing. (Given.)"""
    return tuple([" " * w for _ in range(h)])


def width(p):
    """Return the number of columns of the picture p. (Given.)"""
    return len(p[0])


def height(p):
    """Return the number of rows of the picture p. (Given.)"""
    return len(p)


def beside(p, q):
    """Return the picture with p on the left and q on the right. The tops are level.
    (Given.)"""
    h = max(height(p), height(q))
    left = p + blank(width(p), h - height(p))
    right = q + blank(width(q), h - height(q))
    return tuple([a + b for a, b in zip(left, right)])


def above(p, q):
    """Return the picture with p on top of q. The left sides are level. (Given.)"""
    w = max(width(p), width(q))
    return tuple([row + " " * (w - len(row)) for row in p + q])


def show(p):
    """Print the picture p. (Given.)"""
    for row in p:
        print(row.rstrip())


def fractal(pattern, n):
    """Return the picture that has the pattern inside itself, n levels deep.

    >>> fractal(["###", "# #", "###"], 1)
    ('###', '# #', '###')
    >>> fractal(["# ", "##"], 2)
    ('#   ', '##  ', '# # ', '####')
    >>> fractal(["# #"], 2)
    ('# #   # #',)
    >>> fractal(["###", "# #", "###"], 0)
    ('#',)
    >>> show(fractal([" # ", "###", " # "], 2))
        #
       ###
        #
     #  #  #
    #########
     #  #  #
        #
       ###
        #
    """
    "*** YOUR CODE HERE ***"
