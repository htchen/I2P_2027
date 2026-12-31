"""Week 10 example: dictionaries and sets.

A dictionary is a table from keys to values that finds the value of a key
at once, however large the table is. A set answers the question "is this
element in the collection?" in the same way. Both can change: entries are
added, replaced, and removed.

Run this file:    python3 tables.py

Before you run it: tally("mississippi") counts the letters of the word.
How many keys does the result have, and what is the value of "s"?
"""


def tally(items):
    """Return a dictionary from each different item to the number of times
    that it occurs in the sequence items.

    >>> tally("banana")
    {'b': 1, 'a': 3, 'n': 2}
    """
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


def by_first_letter(words):
    """Return a dictionary from each first letter to the list of the words
    that begin with it.

    >>> by_first_letter(["apple", "bean", "avocado", "corn", "beet"])
    {'a': ['apple', 'avocado'], 'b': ['bean', 'beet'], 'c': ['corn']}
    """
    groups = {}
    for word in words:
        letter = word[0]
        if letter not in groups:
            groups[letter] = []
        groups[letter].append(word)
    return groups


def unique(items):
    """Return the list of the different items, each at its first position.

    >>> unique([3, 1, 3, 2, 1, 3])
    [3, 1, 2]
    """
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def most_common(items):
    """Return the item that occurs most often in the sequence items, which
    is not empty. Of several such items, return the one that occurs first.

    A variation: a second walk, over the table that the first walk built.

    >>> most_common("mississippi")
    'i'
    >>> most_common([3, 1, 3, 2, 1])
    3
    """
    counts = tally(items)
    best = None
    for item in counts:
        if best is None or counts[item] > counts[best]:
            best = item
    return best


def first_repeated(items):
    """Return the first item of the sequence that has occurred before it,
    or None if all items are different.

    A variation of unique: the set of the items seen so far.

    >>> first_repeated([3, 1, 4, 1, 5, 3])
    1
    >>> print(first_repeated("abc"))
    None
    """
    seen = set()
    for item in items:
        if item in seen:
            return item
        seen.add(item)
    return None


def put(table, key1, key2, value):
    """Store the value under the two keys key1 and key2 in the table, a
    dictionary of dictionaries. Return None.

    This is the two-dimensional table of SICP section 3.3.3.

    >>> grades = {}
    >>> put(grades, "ann", "math", 90)
    >>> put(grades, "ann", "art", 85)
    >>> put(grades, "bob", "math", 70)
    >>> grades
    {'ann': {'math': 90, 'art': 85}, 'bob': {'math': 70}}
    """
    if key1 not in table:
        table[key1] = {}
    table[key1][key2] = value


def get(table, key1, key2):
    """Return the value under the two keys in the table, or None if there
    is none.

    >>> grades = {"ann": {"math": 90}}
    >>> get(grades, "ann", "math")
    90
    >>> print(get(grades, "ann", "art"), get(grades, "bob", "math"))
    None None
    """
    if key1 in table and key2 in table[key1]:
        return table[key1][key2]
    return None


print("A dictionary")
prices = {"tea": 30, "milk": 25, "juice": 45}
print("  prices:", prices)
print("  prices['milk']:", prices["milk"], "  'cola' in prices:", "cola" in prices)
prices["cola"] = 35
prices["tea"] = 32
del prices["juice"]
print("  after one new entry, one new value, and one del:", prices)
print("  get with a default:", prices.get("water", 0))
print("  the keys in order:", sorted(prices))
print("  the entries below 34:", [name for name, price in prices.items() if price < 34])

print()
print("Counting and grouping")
word = "mississippi"
counts = tally(word)
print("  tally:", counts)
print("  most_common:", most_common(word))
for letter in sorted(counts):
    print("   ", letter, "#" * counts[letter])
words = ["state", "set", "list", "table", "tuple", "loop", "string"]
print("  by_first_letter:", by_first_letter(words))

print()
print("Sets")
letters = set(word)
print("  the letters of the word, in order:", sorted(letters))
print("  unique:", unique(word), "  first_repeated:", first_repeated(word))
vowels = {"a", "e", "i", "o", "u"}
print("  its vowels:", sorted(letters & vowels),
      "  the others:", sorted(letters - vowels))
letters.add("z")
letters.discard("m")
print("  after add('z') and discard('m'):", sorted(letters))

print()
print("A table with two keys")
grades = {}
put(grades, "ann", "math", 90)
put(grades, "ann", "art", 85)
put(grades, "bob", "math", 70)
print("  grades:", grades)
print("  ann, art:", get(grades, "ann", "art"),
      "  bob, art:", get(grades, "bob", "art"))

print()
print("Keys must not change")
points = {(0, 0): "origin", (1, 0): "east"}
print("  a tuple as a key:", points[(1, 0)])
print("  a list as a key is an error: TypeError, unhashable type: 'list'")
