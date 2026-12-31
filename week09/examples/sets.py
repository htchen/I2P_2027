"""Week 9 example: two representations of sets, and what they cost.

A set is a collection of different values. This file stores a set as a
list in two ways: in any order, and in increasing order. The operations
have the same meaning on both representations, and they need very different
numbers of comparisons. The second half of the file counts them.

    operation        unordered list    ordered list
    is_element       n                 n from the front, log n by halving
    intersection     n * n             n

Run this file:    python3 sets.py

Before you run it: two sets have 1600 elements each. Estimate how many
comparisons intersection needs on unordered lists, and on ordered lists.
"""


# Sets as unordered lists.

def is_element(x, s):
    """Return True if x is an element of the set s.

    >>> is_element(5, [3, 5, 1]), is_element(4, [3, 5, 1])
    (True, False)
    """
    for y in s:
        if y == x:
            return True
    return False


def adjoin(x, s):
    """Return the set that holds x and the elements of the set s.

    >>> adjoin(4, [3, 5, 1]), adjoin(5, [3, 5, 1])
    ([3, 5, 1, 4], [3, 5, 1])
    """
    if is_element(x, s):
        return s
    return s + [x]


def intersection(s, t):
    """Return the set of the elements that are in both s and t.

    >>> intersection([3, 1, 4, 5], [5, 9, 2, 3])
    [3, 5]
    """
    return [x for x in s if is_element(x, t)]


def distinct(items):
    """Return the set of the items of the sequence items.

    >>> distinct("mississippi")
    ['m', 'i', 's', 'p']
    """
    result = []
    for x in items:
        result = adjoin(x, result)
    return result


# Sets as ordered lists.

def is_element_ordered(x, s):
    """Return True if x is an element of the ordered set s.

    >>> is_element_ordered(5, [1, 3, 5, 7]), is_element_ordered(4, [1, 3, 5, 7])
    (True, False)
    """
    for y in s:
        if y == x:
            return True
        if y > x:
            return False
    return False


def adjoin_ordered(x, s):
    """Return the ordered set that holds x and the elements of the ordered set s.

    >>> adjoin_ordered(4, [1, 3, 5]), adjoin_ordered(3, [1, 3, 5])
    ([1, 3, 4, 5], [1, 3, 5])
    """
    i = 0
    while i < len(s) and s[i] < x:
        i = i + 1
    if i < len(s) and s[i] == x:
        return s
    return s[:i] + [x] + s[i:]


def intersection_ordered(s, t):
    """Return the ordered set of the elements that are in both s and t.

    >>> intersection_ordered([1, 3, 5, 7, 9], [2, 3, 4, 7, 8, 9])
    [3, 7, 9]
    """
    result = []
    i, j = 0, 0
    while i < len(s) and j < len(t):
        if s[i] == t[j]:
            result = result + [s[i]]
            i, j = i + 1, j + 1
        elif s[i] < t[j]:
            i = i + 1
        else:
            j = j + 1
    return result


def is_element_fast(x, s):
    """Return True if x is an element of the ordered set s, by halving.

    >>> is_element_fast(23, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31])
    True
    >>> is_element_fast(4, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31])
    False
    """
    low, high = 0, len(s) - 1
    while low <= high:
        middle = (low + high) // 2
        if s[middle] == x:
            return True
        if s[middle] < x:
            low = middle + 1
        else:
            high = middle - 1
    return False


def ordered_set(items):
    """Return the ordered set of the items of the sequence items. Putting
    one item after the other into its place sorts the items.

    >>> ordered_set([3, 1, 4, 1, 5, 9, 2, 6, 5, 3])
    [1, 2, 3, 4, 5, 6, 9]
    """
    result = []
    for x in items:
        result = adjoin_ordered(x, result)
    return result


# The same functions again, but each returns how much work it would do.

def looks_of_is_element(x, s):
    """Return the number of elements that is_element(x, s) looks at.

    >>> looks_of_is_element(5, [3, 5, 1]), looks_of_is_element(4, [3, 5, 1])
    (2, 3)
    """
    looks = 0
    for y in s:
        looks = looks + 1
        if y == x:
            return looks
    return looks


def looks_of_intersection(s, t):
    """Return the number of elements that intersection(s, t) looks at.

    >>> looks_of_intersection([3, 1, 4, 5], [5, 9, 2, 3])
    13
    """
    return sum([looks_of_is_element(x, t) for x in s])


def passes_of_intersection_ordered(s, t):
    """Return the number of passes of the loop of intersection_ordered(s, t).

    >>> passes_of_intersection_ordered([1, 3, 5, 7, 9], [2, 3, 4, 7, 8, 9])
    8
    """
    passes = 0
    i, j = 0, 0
    while i < len(s) and j < len(t):
        passes = passes + 1
        if s[i] == t[j]:
            i, j = i + 1, j + 1
        elif s[i] < t[j]:
            i = i + 1
        else:
            j = j + 1
    return passes


def passes_of_is_element_fast(x, s):
    """Return the number of passes of the loop of is_element_fast(x, s).

    >>> passes_of_is_element_fast(4, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31])
    4
    """
    passes = 0
    low, high = 0, len(s) - 1
    while low <= high:
        passes = passes + 1
        middle = (low + high) // 2
        if s[middle] == x:
            return passes
        if s[middle] < x:
            low = middle + 1
        else:
            high = middle - 1
    return passes


print("Sets as unordered lists")
vowels = ["a", "e", "i", "o", "u"]
word = distinct("education")
print("  the letters of 'education':", word)
print("  the vowels among them:", intersection(word, vowels))
print("  with 'y':", adjoin("y", vowels), "  with 'a':", adjoin("a", vowels))

print()
print("Sets as ordered lists")
drawn = [31, 4, 15, 9, 26, 5, 35, 9, 4]
print("  the numbers drawn:", drawn)
print("  as an ordered set:", ordered_set(drawn))
print("  in common with the multiples of 5:",
      intersection_ordered(ordered_set(drawn), list(range(0, 40, 5))))

print()
print("The work of intersection for two sets of n elements")
print("  (the multiples of 2 and the multiples of 3)")
for n in [100, 200, 400, 800, 1600]:
    twos, threes = list(range(0, 2 * n, 2)), list(range(0, 3 * n, 3))
    common = intersection_ordered(twos, threes)
    print("  n =", n, "  in common:", len(common),
          "  unordered:", looks_of_intersection(twos, threes),
          "  ordered:", passes_of_intersection_ordered(twos, threes))

print()
print("The work of a search for a value that is not there")
for n in [1000, 10000, 100000, 1000000]:
    odd = list(range(1, 2 * n, 2))
    print("  n =", n, "  from the front:", looks_of_is_element(2 * n, odd),
          "  by halving:", passes_of_is_element_fast(2 * n, odd))
