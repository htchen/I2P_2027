# Week 7 Practice - Problem 18 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p18_read_and_review_the_peaks_of_a_list.py

"""
# Read and Review: The Peaks of a List

A *peak* of a list of numbers is an item that is larger than both of its
neighbours. The first item and the last item have one neighbour only, so
they are never peaks. The function `peaks` below returns a list of the
peaks of a list, in their order. It is right.

Six people have each changed `peaks`, and the results are `peaks_a` to
`peaks_f`. Each of them says: "my version returns the same results." Read
the six versions and review them. Below the functions, replace each `"?"`:

- by the string `"same"`, if the version returns the same list as `peaks`
  for every list of integers;
- by a list of integers for which the version and `peaks` return different
  lists, if it does not.

`change_a` belongs to `peaks_a`, `change_b` to `peaks_b`, and so on. Do
not change the functions.

Decide by reading first. Ask what each change does to a list with two
equal neighbours, to a short list, and at the two ends of a list. Then you
may call the functions at the prompt, to test what you think.

A list of yours has at most 6 items. A list that shows the difference but
is longer than it needs to be earns a part of the points.
"""


def peaks(items):
    """Return a list of the items that are larger than both of their neighbours.

    >>> peaks([1, 5, 2, 4, 3])
    [5, 4]
    >>> peaks([3, 2, 1])
    []
    """
    result = []
    for k in range(1, len(items) - 1):
        if items[k - 1] < items[k] and items[k] > items[k + 1]:
            result = result + [items[k]]
    return result


def peaks_a(items):
    """A changed version of peaks: the loop visits every position."""
    result = []
    for k in range(len(items)):
        if 0 < k < len(items) - 1:
            if items[k - 1] < items[k] and items[k] > items[k + 1]:
                result = result + [items[k]]
    return result


def peaks_b(items):
    """A changed version of peaks: one comprehension."""
    return [items[k] for k in range(1, len(items) - 1)
            if items[k - 1] < items[k] > items[k + 1]]


def peaks_c(items):
    """A changed version of peaks: another comparison."""
    result = []
    for k in range(1, len(items) - 1):
        if items[k - 1] < items[k] and items[k] >= items[k + 1]:
            result = result + [items[k]]
    return result


def peaks_d(items):
    """A changed version of peaks: the largest of three items."""
    result = []
    for k in range(1, len(items) - 1):
        if max(items[k - 1:k + 2]) == items[k] and items[k] != items[k + 1]:
            result = result + [items[k]]
    return result


def peaks_e(items):
    """A changed version of peaks: another end of the loop."""
    result = []
    for k in range(1, len(items) - 2):
        if items[k - 1] < items[k] and items[k] > items[k + 1]:
            result = result + [items[k]]
    return result


def peaks_f(items):
    """A changed version of peaks: another start of the loop."""
    result = []
    for k in range(len(items) - 1):
        if items[k - 1] < items[k] and items[k] > items[k + 1]:
            result = result + [items[k]]
    return result


change_a = "?"
change_b = "?"
change_c = "?"
change_d = "?"
change_e = "?"
change_f = "?"
