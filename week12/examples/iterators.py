"""Week 12 example: iterators, and the for statement written by hand.

iter(x) returns an iterator over the iterable x, and next(it) returns the
next item and moves on. A for statement does nothing else: it calls iter
once and next again and again. The functions of this file do by hand what
the for statement, sum, and the operator in do for us.

Run this file:    python3 iterators.py

Before you run it: it = iter([1, 2, 3, 4, 5, 6]). What is the value of
list(zip(it, it))? And what is left in it afterwards?
"""

END = ["the end"]    # one object that is an item of no series


def show_all(iterable):
    """Print every item of an iterable, as a for statement would.

    >>> show_all("hi")
    h
    i
    >>> show_all({"tea": 35, "milk": 25})
    tea
    milk
    """
    it = iter(iterable)
    x = next(it, END)
    while x is not END:
        print(x)
        x = next(it, END)


def total_of(iterable):
    """Return the sum of the numbers of an iterable, without for and sum.

    >>> total_of([4, 5, 6])
    15
    >>> total_of(range(101))
    5050
    >>> total_of([])
    0
    """
    it = iter(iterable)
    result = 0
    x = next(it, END)
    while x is not END:
        result = result + x
        x = next(it, END)
    return result


def contains(iterable, target):
    """Return True if target is an item of the iterable, as the operator in does.

    The search stops at the first item that is equal to the target. If the
    iterable is an iterator, the items after that one are still in it.

    >>> contains([3, 1, 4], 4), contains([3, 1, 4], 5)
    (True, False)
    >>> it = iter("python")
    >>> contains(it, "t")
    True
    >>> list(it)
    ['h', 'o', 'n']
    """
    it = iter(iterable)
    x = next(it, END)
    while x is not END:
        if x == target:
            return True
        x = next(it, END)
    return False


def first_where(test, iterable):
    """Return the first item for which test is true, or None if there is none.

    >>> first_where(lambda x: x > 10, [4, 8, 15, 16, 23])
    15
    >>> print(first_where(lambda x: x > 100, [4, 8, 15]))
    None
    """
    for x in iterable:
        if test(x):
            return x
    return None


def spread(numbers):
    """Return the difference between the largest and the smallest number.

    The function walks over the numbers twice, so it makes a list first:
    an iterator could be walked over only once.

    >>> spread([3, 9, 4])
    6
    >>> spread(iter([3, 9, 4]))
    6
    """
    numbers = list(numbers)
    return max(numbers) - min(numbers)


print("iter and next")
s = [10, 20, 30]
it = iter(s)
print("  three calls of next:", next(it), next(it), next(it))
print("  a fourth call, with a second argument:", next(it, "no more"))
print("  the list is as it was:", s)

print()
print("Two iterators and three names")
a = iter(s)
b = iter(s)
c = a
print("  next(a), next(c), next(b):", next(a), next(c), next(b))
print("  iter(a) is a:", iter(a) is a, "  iter(s) is s:", iter(s) is s)

print()
print("The for statement by hand")
show_all(["one", "two"])
print("  total_of(range(101)):", total_of(range(101)))

print()
print("An iterator is used once")
it = iter([4, 7, 1, 9])
print("  max(it), then sum(it):", max(it), sum(it))
it = iter([1, 2, 3, 4, 5])
print("  3 in it:", 3 in it, "  then next(it):", next(it), "  then list(it):", list(it))
it = iter([3, 8, 1, 9, 4])
print("  first_where(above 5):", first_where(lambda x: x > 5, it),
      "  left in the iterator:", list(it))

print()
print("A loop over a list that changes")
numbers = [2, 4, 6, 7]
for x in numbers:
    if x % 2 == 0:
        numbers.remove(x)
print("  the even numbers were to be removed from [2, 4, 6, 7]:", numbers)
numbers = [2, 4, 6, 7]
for x in list(numbers):
    if x % 2 == 0:
        numbers.remove(x)
print("  the same loop over a copy of the list:", numbers)

print()
print("One iterator, given twice")
it = iter([1, 2, 3, 4, 5, 6])
print("  list(zip(it, it)):", list(zip(it, it)), "  left:", list(it))
