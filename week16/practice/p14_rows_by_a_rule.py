# Week 16 Practice - Problem 14 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p14_rows_by_a_rule.py

"""
# Rows by a Rule

In section 9 of the lecture a generator made the rows of a triangle from
the top down: every row came from the row above it. Here the rule that
makes a row is a parameter.

A row is a string of stars and spaces. In the next row, what stands at a
place depends on three places of the row above: the place to the left,
the place straight above, and the place to the right. A place outside
the row counts as a space. Three places that are a star or a space make
eight cases, and a rule says for each case whether the new place gets a
star.

A rule is given as one integer from 0 to 255. Read the three places as a
number in binary notation, with 1 for a star: the left place counts 4,
the place above counts 2, and the right place counts 1. This number `k`
is from 0 to 7. The new place gets a star if digit number `k` of the
rule, in binary notation, is 1: that is, if `rule // 2 ** k % 2` is 1.

For example, the rule 90 is 01011010 in binary notation. Its digits 1,
3, 4, and 6 are 1, and these are the cases in which exactly one of the
places to the left and to the right has a star.

```text
left, above, right    * * *   * * .   * . *   * . .   . * *   . * .   . . *   . . .
k                       7       6       5       4       3       2       1       0
rule 90                 .       *       .       *       *       .       *       .
```

Write the generator function `automaton(rule, first)`. `first` is the
first row, a string of stars and spaces that is not empty. The generator
yields `first`, then the row that the rule makes from it, then the row
that the rule makes from that one, and so on without end. Every row is
as long as the first.

The file gives you `take`, to look at the first rows.

## Restrictions

- Do not import anything.
"""


def take(n, iterable):
    """Return a list of the first n items of the iterable. (Given.)"""
    return [item for _, item in zip(range(n), iterable)]


def automaton(rule, first):
    """Yield the row first, and then without end the row that the rule makes from the
    row before.

    >>> take(4, automaton(90, "   *   "))
    ['   *   ', '  * *  ', ' *   * ', '* * * *']
    >>> take(3, automaton(254, "  *  "))
    ['  *  ', ' *** ', '*****']
    >>> for row in take(5, automaton(30, "    *    ")):
    ...     print(row.rstrip())
        *
       ***
      **  *
     ** ****
    **  *   *
    """
    "*** YOUR CODE HERE ***"
