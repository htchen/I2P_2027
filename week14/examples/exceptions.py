"""Week 14 example: exceptions.

A function that has no result to return raises an exception. The exception
ends the function and then its callers, one after the other, until a try
statement handles it. So the function that notices a problem and the
function that knows what to do about it can be far apart.

Run this file:    python3 exceptions.py

Before you run it: the table below has four columns of measurements, as
they were typed. One column is empty, and one holds a word that is no
number. The demonstration asks for the mean of each column, and of a
column that does not exist. Which of the five lines show a number?
"""


def mean(numbers):
    """Return the mean of a list of numbers.

    >>> mean([1, 2, 6])
    3.0
    >>> mean([])
    Traceback (most recent call last):
        ...
    ValueError: an empty list has no mean
    """
    if len(numbers) == 0:
        raise ValueError("an empty list has no mean")
    return sum(numbers) / len(numbers)


def numbers_of(words):
    """Return the list of the numbers that the strings of the list words show.

    A string that shows no number is an error, and float raises it.

    >>> numbers_of(["1.5", "2", "-4"])
    [1.5, 2.0, -4.0]
    >>> numbers_of(["1.5", "two"])
    Traceback (most recent call last):
        ...
    ValueError: could not convert string to float: 'two'
    """
    return [float(word) for word in words]


def column_mean(table, name):
    """Return the mean of the column name of the table.

    The table is a dictionary: the name of a column, and the list of its
    entries as strings. This function has no try statement. An exception
    that mean, numbers_of, or the dictionary raises passes through it.

    >>> column_mean({"a": ["1", "2", "6"]}, "a")
    3.0
    >>> column_mean({"a": ["1", "2", "6"]}, "b")
    Traceback (most recent call last):
        ...
    KeyError: 'b'
    """
    return mean(numbers_of(table[name]))


def show_column(table, name):
    """Print the mean of a column, or the reason why it has none.

    >>> show_column({"a": ["1", "2", "6"], "b": []}, "a")
    a: the mean is 3.0
    >>> show_column({"a": ["1", "2", "6"], "b": []}, "b")
    b: no mean, because an empty list has no mean
    >>> show_column({"a": ["1", "2", "6"], "b": []}, "c")
    c: there is no such column
    """
    try:
        m = column_mean(table, name)
        print(f"{name}: the mean is {m}")
    except KeyError:
        print(f"{name}: there is no such column")
    except ValueError as e:
        print(f"{name}: no mean, because {e}")


def class_of_error(function, x):
    """Return the name of the class of the exception that function(x) raises.

    If the call raises nothing, return the string 'no exception'. The
    clause names Exception, so it handles the exceptions of every
    subclass: that is right for a function whose task is to report them.

    >>> class_of_error(int, "12a")
    'ValueError'
    >>> class_of_error(lambda d: d["k"], {})
    'KeyError'
    >>> class_of_error(abs, -3)
    'no exception'
    """
    try:
        function(x)
    except Exception as e:
        return type(e).__name__
    return "no exception"


def is_lookup_error(function, x):
    """Return True if function(x) raises an IndexError or a KeyError.

    Both are subclasses of LookupError, and one clause handles both. An
    exception of another class is not handled here: it leaves this
    function as well.

    >>> is_lookup_error(lambda s: s[5], [1, 2])
    True
    >>> is_lookup_error(lambda d: d["k"], {"k": 1})
    False
    >>> is_lookup_error(lambda s: s[0] / 0, [1, 2])
    Traceback (most recent call last):
        ...
    ZeroDivisionError: division by zero
    """
    try:
        function(x)
    except LookupError:
        return True
    return False


class TableError(Exception):
    """A mistake in a table or in a question about it."""


def careful_mean(table, name):
    """Return the mean of a column, or raise a TableError that names the column.

    The exceptions of the functions below this one speak of lists and of
    strings. This function turns them into exceptions that speak of the
    table: it handles one exception and raises another.

    >>> careful_mean({"a": ["1", "2", "6"]}, "a")
    3.0
    >>> try:
    ...     careful_mean({"a": ["1", "two"]}, "a")
    ... except TableError as e:
    ...     print(e)
    column 'a': could not convert string to float: 'two'
    """
    if name not in table:
        raise TableError(f"the table has no column {name!r}")
    try:
        return mean(numbers_of(table[name]))
    except ValueError as e:
        raise TableError(f"column {name!r}: {e}")


def items_by_hand(iterable):
    """Return the list of the items of iterable, taken with next.

    The end of an iterator is an exception too, StopIteration, and here it
    is no mistake: the loop waits for it.

    >>> items_by_hand("abc")
    ['a', 'b', 'c']
    >>> items_by_hand(range(0))
    []
    """
    it = iter(iterable)
    result = []
    while True:
        try:
            x = next(it)
        except StopIteration:
            return result
        result.append(x)


measurements = {
    "height": ["1.70", "1.82", "1.65"],
    "weight": [],
    "age": ["21", "twenty", "19"],
    "shoe": ["42", "44"],
}

print("The mean of every column, and of one that does not exist")
for column in ["height", "weight", "age", "shoe", "income"]:
    show_column(measurements, column)

print()
print("Which class of exception?")
print("  int('12a'):", class_of_error(int, "12a"))
print("  1 / 0:", class_of_error(lambda x: 1 / x, 0))
print("  [10, 20][5]:", class_of_error(lambda k: [10, 20][k], 5))
print("  len(5):", class_of_error(len, 5))
print("  abs(-5):", class_of_error(abs, -5))

print()
print("One clause for a class and for its subclasses")
print("  a missing position:", is_lookup_error(lambda s: s[5], [1, 2]))
print("  a missing key:", is_lookup_error(lambda d: d["k"], {}))
print("  an item that is there:", is_lookup_error(lambda s: s[0], [1, 2]))

print()
print("Exceptions that speak of the table")
for column in ["height", "weight", "age", "income"]:
    try:
        print(f"  {column}: {careful_mean(measurements, column):.2f}")
    except TableError as e:
        print("  TableError:", e)

print()
print("A for statement, written by hand")
print("  the items of 'abc':", items_by_hand("abc"))
print("  the items of an empty range:", items_by_hand(range(0)))
