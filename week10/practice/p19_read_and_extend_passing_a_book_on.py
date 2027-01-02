# Week 10 Practice - Problem 19 - Intermediate (about 25 minutes)
# Check the examples:  python3 -m doctest p19_read_and_extend_passing_a_book_on.py

"""
# Read and Extend: Passing a Book On

The file below holds a small program for a library. It keeps the copies
that are on the shelf, the books that each member holds, and a history
of what has happened. Read it before you write anything: find out what
each function returns, which rules a loan must follow, and what the
history records.

Add one function, `pass_on(library, giver, taker, title)`. The member
`giver` hands a book straight to the member `taker`, and the book does
not wait on the shelf in between.

- For the library this is a return by `giver`, followed at once by a
  loan to `taker`. Afterwards everything is as these two steps leave it,
  the history too, and the function returns `True`.
- It is possible only if `giver` holds the book, and if `taker` may hold
  it by the rules that the program has for a loan. How many copies stand
  on the shelf does not matter.
- If it is not possible, the function returns `False` and nothing
  changes: not the loans, not their order, not the shelf, and not the
  history.

Work with the given functions, and do not change them. Your function has
no index, and it does not look into the library itself: many of the
hidden tests replace the given functions by others, which store a
library in another way.

`giver` and `taker` are two different members. The names of the members
and the titles are strings.

## Restrictions

- Do not use indexing or slicing.
"""


LIMIT = 3          # a member may hold this many books, and no more


def make_counter():
    """Return a function that returns 1, 2, 3, and so on: at every call the
    next number. (Given.)"""
    count = 0

    def next_number():
        nonlocal count
        count = count + 1
        return count

    return next_number


def make_library():
    """Return a new library: no books, no loans, and an empty history. (Given.)"""
    return {"shelf": {}, "loans": {}, "events": [], "number": make_counter()}


def add_copies(library, title, n):
    """Put n more copies of the book title on the shelf. (Given.)"""
    shelf = library["shelf"]
    shelf[title] = shelf.get(title, 0) + n


def on_shelf(library, title):
    """Return the number of copies of the book title on the shelf. (Given.)"""
    return library["shelf"].get(title, 0)


def loans_of(library, member):
    """Return a new list of the titles that the member holds, the earliest
    loan first. (Given.)"""
    return list(library["loans"].get(member, []))


def holders(library, title):
    """Return a new list of the members who hold the book title, in the order
    of their names. (Given.)"""
    result = []
    for member in library["loans"]:
        if title in library["loans"][member]:
            result.append(member)
    result.sort()
    return result


def copies(library, title):
    """Return the number of copies of the book title that the library owns:
    those on the shelf and those that members hold. (Given.)"""
    return on_shelf(library, title) + len(holders(library, title))


def may_borrow(library, member, title):
    """Return True if the member may borrow the book title now. (Given.)"""
    held = loans_of(library, member)
    if title in held or len(held) >= LIMIT:
        return False
    return on_shelf(library, title) > 0


def record(library, what, member, title):
    """Write an event with the next number at the end of the history. (Given.)"""
    number = library["number"]()
    library["events"].append((number, what, member, title))


def borrow(library, member, title):
    """Lend the book title to the member, if the member may borrow it. Return
    True if the book was lent, and False if not. (Given.)"""
    if not may_borrow(library, member, title):
        return False
    library["shelf"][title] = library["shelf"][title] - 1
    if member not in library["loans"]:
        library["loans"][member] = []
    library["loans"][member].append(title)
    record(library, "borrow", member, title)
    return True


def give_back(library, member, title):
    """Take the book title back from the member. Return True if the member
    held it, and False if not. (Given.)"""
    if title not in loans_of(library, member):
        return False
    library["loans"][member].remove(title)
    if library["loans"][member] == []:
        del library["loans"][member]
    library["shelf"][title] = library["shelf"][title] + 1
    record(library, "return", member, title)
    return True


def history(library):
    """Return a new list of the events so far, the earliest first. An event is
    a tuple (number, what, member, title). (Given.)"""
    return list(library["events"])


def members(library):
    """Return a list of the members who hold a book, in the order of their
    names. (Given.)"""
    return sorted(library["loans"])


def titles(library):
    """Return a list of the titles of the library, in increasing order. (Given.)"""
    return sorted(library["shelf"])


def report(library):
    """Return a list with one string for each member who holds a book: the
    name and the number of books. (Given.)"""
    lines = []
    for member in members(library):
        count = len(loans_of(library, member))
        lines.append(f"{member}: {count}")
    return lines


def pass_on(library, giver, taker, title):
    """Let the member giver hand the book title to the member taker. Return
    True if the book was handed on, and False if that was not possible.

    >>> library = make_library()
    >>> add_copies(library, "Emma", 1)
    >>> borrow(library, "ann", "Emma")
    True
    >>> pass_on(library, "ann", "bob", "Emma")
    True
    >>> loans_of(library, "ann"), loans_of(library, "bob"), on_shelf(library, "Emma")
    ([], ['Emma'], 0)
    >>> pass_on(library, "ann", "bob", "Emma")
    False
    >>> for event in history(library):
    ...     print(event)
    (1, 'borrow', 'ann', 'Emma')
    (2, 'return', 'ann', 'Emma')
    (3, 'borrow', 'bob', 'Emma')
    """
    "*** YOUR CODE HERE ***"
