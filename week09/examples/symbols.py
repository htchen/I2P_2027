"""Week 9 example: names, symbols, and association lists.

A name is evaluated: Python looks it up and finds a value. A string is a
value by itself. A string that is used as a name, and only compared with
==, is a symbol. isinstance asks which type a value has, so a program can
tell the numbers from the symbols in the same data.

An association list is a list of pairs (key, value). It is the simplest
table that a program can build.

Run this file:    python3 symbols.py

Before you run it, predict the three lists that the first part prints.
"""


def is_number(v):
    """Return True if the value v is a number.

    >>> is_number(2.5), is_number("2.5")
    (True, False)
    """
    return isinstance(v, (int, float))


def is_symbol(v):
    """Return True if the value v is a symbol.

    >>> is_symbol("pear"), is_symbol(7)
    (True, False)
    """
    return isinstance(v, str)


def kind(v):
    """Return the name of the kind of the value v, as a symbol.

    >>> kind(3), kind("x"), kind(("+", "x", 3)), kind([3])
    ('number', 'symbol', 'tuple', 'something else')
    """
    if is_number(v):
        return "number"
    if is_symbol(v):
        return "symbol"
    if isinstance(v, tuple):
        return "tuple"
    return "something else"


def memq(symbol, items):
    """Return the part of the list items that begins with the first
    occurrence of symbol, or False if the symbol is not in the list. This
    is what memq does in Scheme.

    >>> memq("pear", ["apple", "pear", "plum"])
    ['pear', 'plum']
    >>> memq("peach", ["apple", "pear", "plum"])
    False
    """
    for i in range(len(items)):
        if items[i] == symbol:
            return items[i:]
    return False


def lookup(key, table):
    """Return the value that the association list table gives for key.

    If no pair of the table has the key, return None.

    >>> lookup("pear", [("apple", 30), ("pear", 45)])
    45
    >>> print(lookup("plum", [("apple", 30), ("pear", 45)]))
    None
    """
    for k, value in table:
        if k == key:
            return value
    return None


def has_key(key, table):
    """Return True if a pair of the association list table has the key.

    >>> has_key("pear", [("apple", 30), ("pear", 45)])
    True
    >>> has_key("plum", [("apple", 30), ("pear", 45)])
    False
    """
    return key in [k for k, value in table]


def tally(items):
    """Return an association list that gives, for every different item of
    the sequence items, the number of its occurrences. The keys are in the
    order in which the items first appear.

    >>> tally(["b", "a", "b", "b"])
    [('b', 3), ('a', 1)]
    >>> tally("abracadabra")
    [('a', 5), ('b', 2), ('r', 2), ('c', 1), ('d', 1)]
    """
    table = []
    for item in items:
        if not has_key(item, table):
            table = table + [(item, len([x for x in items if x == item]))]
    return table


def bill(order, prices):
    """Return the price of an order. The order is a list of symbols and
    numbers: a number says how many of the next symbol are wanted, and a
    symbol without a number in front of it is wanted once.

    >>> bill(["apple", 3, "pear"], [("apple", 30), ("pear", 45)])
    165
    >>> bill([], [("apple", 30)])
    0
    """
    total, amount = 0, 1
    for item in order:
        if is_number(item):
            amount = item
        else:
            total = total + amount * lookup(item, prices)
            amount = 1
    return total


def translate(words, dictionary):
    """Return the list of words, each replaced by what the association list
    dictionary gives for it. A word that the dictionary does not have
    stays as it is.

    >>> translate(["one", "plus", "two"], [("one", "un"), ("two", "deux")])
    ['un', 'plus', 'deux']
    """
    result = []
    for word in words:
        if has_key(word, dictionary):
            result = result + [lookup(word, dictionary)]
        else:
            result = result + [word]
    return result


print("Names and symbols")
a = 3
b = "a"
print("  [a, b, 'b'] is", [a, b, "b"])
print("  the kinds:", [kind(v) for v in [a, b, "b", ("a", b), [a]]])
print("  the symbols of a mixed list:",
      [v for v in ["x", 3, "y", 4.5, "x", "3"] if is_symbol(v)])

print()
print("Looking for a symbol")
fruit = ["apple", "pear", "plum"]
print("  memq('pear', fruit):", memq("pear", fruit))
print("  memq('peach', fruit):", memq("peach", fruit))
print("  'pear' in fruit:", "pear" in fruit)

print()
print("Association lists")
prices = [("apple", 30), ("pear", 45), ("plum", 12)]
print("  the price of a pear:", lookup("pear", prices))
print("  the price of a peach:", lookup("peach", prices))
order = [2, "apple", "pear", 10, "plum"]
print("  the order", order, "costs", bill(order, prices))

print()
print("Counting symbols")
sentence = "the cat and the dog and the bird".split()
print("  the words:", sentence)
for word, count in tally(sentence):
    print("  " + word + ":", count)

print()
print("A translator")
french = [("the", "le"), ("cat", "chat"), ("and", "et"), ("dog", "chien")]
print(" ", " ".join(translate(sentence, french)))
