"""Week 7 example: Python's sequences.

Lists, tuples, strings, and ranges share one set of operations: len, an
index, a slice, in, and the for statement.

Run this file:    python3 python_sequences.py

Predict each printed line before you run the file. Then change the list
`digits` at the bottom and predict again.
"""


def total_list(s):
    """Return the sum of the numbers of the sequence s.

    >>> total_list([3, 1, 4])
    8
    >>> total_list(range(1, 101))
    5050
    >>> total_list([])
    0
    """
    result = 0
    for x in s:
        result = result + x
    return result


def mean(s):
    """Return the mean of the numbers of the sequence s, which is not empty.

    >>> mean([3, 1, 4, 1, 5])
    2.8
    >>> mean((10, 20))
    15.0
    """
    return total_list(s) / len(s)


def is_sorted(s):
    """Return True if no item of the sequence s is larger than the item after it.

    >>> is_sorted([1, 1, 3, 4, 5])
    True
    >>> is_sorted([3, 1, 4])
    False
    >>> is_sorted("abc")
    True
    """
    for i in range(len(s) - 1):
        if s[i] > s[i + 1]:
            return False
    return True


def positions(s, x):
    """Return the list of the positions at which x occurs in the sequence s.

    >>> positions([3, 1, 4, 1, 5], 1)
    [1, 3]
    >>> positions("banana", "a")
    [1, 3, 5]
    >>> positions([3, 1, 4], 9)
    []
    """
    result = []
    for i in range(len(s)):
        if s[i] == x:
            result = result + [i]
    return result


def count_of(s, x):
    """Return the number of items of the sequence s that are equal to x.

    >>> count_of([1, 2, 1], 1)
    2
    >>> count_of("banana", "a")
    3
    >>> count_of(range(10), 3)
    1
    """
    result = 0
    for y in s:
        if y == x:
            result = result + 1
    return result


def smallest_and_largest(s):
    """Return the smallest and the largest item of the sequence s, as a tuple.

    >>> smallest_and_largest([3, 1, 4, 1, 5])
    (1, 5)
    >>> low, high = smallest_and_largest("python")
    >>> low + high
    'hy'
    """
    return min(s), max(s)


def without(s, k):
    """Return the list s without the item at position k.

    A variation: two slices and a +. The list s itself is not changed.

    >>> without([3, 1, 4, 1, 5], 2)
    [3, 1, 1, 5]
    >>> without([3, 1, 4], 0)
    [1, 4]
    """
    return s[:k] + s[k + 1:]


def digit_sum(n):
    """Return the sum of the digits of the integer n, for n >= 0.

    >>> digit_sum(2027)
    11
    >>> digit_sum(0)
    0
    """
    result = 0
    for ch in str(n):
        result = result + int(ch)
    return result


def is_palindrome(text):
    """Return True if the string text reads the same backwards.

    >>> is_palindrome("level")
    True
    >>> is_palindrome("lever")
    False
    """
    return text == text[::-1]


digits = [3, 1, 4, 1, 5]

print("Indexing and slicing the list", digits)
print("  len(digits)  =", len(digits))
print("  digits[0]    =", digits[0])
print("  digits[-1]   =", digits[-1])
print("  digits[1:3]  =", digits[1:3])
print("  digits[2:]   =", digits[2:])
print("  digits[:2]   =", digits[:2])
print("  digits[::-1] =", digits[::-1])
print("  [0] + digits =", [0] + digits)
print("  4 in digits  =", 4 in digits)
print("  the list is still", digits)

print()
print("The same operations on a tuple, a string, and a range")
point = (3, 4)
word = "python"
evens = range(0, 10, 2)
print("  point[0], point[-1]:", point[0], point[-1], "  len(point):", len(point))
print("  word[0], word[-1]:", word[0], word[-1], "  word[1:4]:", word[1:4])
print("  evens[1], evens[-1]:", evens[1], evens[-1], "  list(evens):", list(evens))
print("  'th' in word:", "th" in word, "  6 in evens:", 6 in evens)

print()
print("Loops over sequences")
print("  total_list(digits) =", total_list(digits))
print("  mean(digits) =", mean(digits))
print("  is_sorted(digits) =", is_sorted(digits))
print("  is_sorted(sorted(digits)) =", is_sorted(sorted(digits)))
print("  positions(digits, 1) =", positions(digits, 1))
print("  without(digits, 2) =", without(digits, 2))

print()
print("Tuples group values, and a for statement can unpack them")
scores = [("Ada", 90), ("Alan", 85), ("Grace", 95)]
for name, score in scores:
    print(f"  {name} has {score} points")
low, high = smallest_and_largest([score for name, score in scores])
print(f"  the scores go from {low} to {high}")

print()
print("A number as a sequence of characters")
print("  str(2027) =", str(2027), "  digit_sum(2027) =", digit_sum(2027))
print("  is_palindrome(str(12321)) =", is_palindrome(str(12321)))
