# Week 7 Practice - Problem 10 - Standard (about 12 minutes)
# Check the examples:  python3 -m doctest p10_find_and_fix_the_longest_run.py

"""
# Find and Fix: The Longest Run

A *run* in a list is a stretch of equal items that stand next to each other.
The list `[1, 1, 2, 2, 2, 3]` has three runs, of the lengths 2, 3, and 1.

`longest_run(s)` is supposed to return the length of the longest run in the
list `s`, and 0 for the empty list.

```python
def longest_run(s):
    best, current = 0, 0
    for k in range(len(s)):
        if k > 0 and s[k] == s[k - 1]:
            current = current + 1
        else:
            best = max(best, current)
            current = 1
    return best
```

The function has a bug. Do two things.

1. Bind the name `counterexample` to a list for which `longest_run` returns
   the wrong answer. For many lists the function is right, so choose with
   care.
2. Write `fixed_longest_run(s)`, which returns the correct answer for every
   list `s`.
"""


counterexample = [1, 1, 2, 2, 2, 3]


def fixed_longest_run(s):
    """Return the length of the longest run of equal neighbours in the list s.

    >>> fixed_longest_run([1, 1, 2, 2, 2, 3])
    3
    >>> fixed_longest_run([4, 5, 6])
    1
    >>> fixed_longest_run([])
    0
    """
    "*** YOUR CODE HERE ***"
