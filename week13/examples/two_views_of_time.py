"""Week 13 example: two views of time.

A bank account is written twice. The first account is an object: it holds
the balance of this moment, and a withdrawal changes it. The second is a
stream: it holds every balance that the account has had, and nothing in
it ever changes.

Then two people share the account. With the object, a withdrawal is two
steps, a read and a write, and the steps of two withdrawals can come in
six orders. With the stream there are no steps, but the amounts of the
two people must be put into one stream, and somebody has to say in which
order.

Run this file:    python3 two_views_of_time.py

Before you run it: the account holds 100. Peter withdraws 10, and Paul
withdraws 25. In how many of the six orders is the balance 65 at the end?
What is it in the others?
"""

from sicp import stream, stream_first, stream_rest, empty_stream


# ----- the first view: an object with state -----

class Account:
    """A bank account: an object with a balance that changes.

    >>> account = Account(100)
    >>> account.withdraw(10)
    90
    >>> account.withdraw(25)
    65
    """
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        self.balance = self.balance - amount
        return self.balance


def withdrawal(account, amount):
    """Return the two steps of a withdrawal as a list of two functions
    without parameters. The first reads the balance of the account, and
    the second writes the new balance.

    >>> account = Account(100)
    >>> read, write = withdrawal(account, 10)
    >>> read()
    >>> account.balance
    100
    >>> write()
    >>> account.balance
    90
    """
    seen = 0

    def read():
        nonlocal seen
        seen = account.balance

    def write():
        account.balance = seen - amount

    return [read, write]


def whole_withdrawal(account, amount):
    """Return a withdrawal as a list of one step, which reads and writes.

    >>> account = Account(100)
    >>> whole_withdrawal(account, 10)[0]()
    >>> account.balance
    90
    """
    def read_and_write():
        account.balance = account.balance - amount

    return [read_and_write]


PEOPLE = ["Peter", "Paul"]
AMOUNTS = [10, 25]

# An order is a list of pairs (person, step). Person 0 is Peter, and person
# 1 is Paul. Each person keeps the order of their own steps.
SIX_ORDERS = [
    [(0, 0), (0, 1), (1, 0), (1, 1)],
    [(1, 0), (1, 1), (0, 0), (0, 1)],
    [(0, 0), (1, 0), (0, 1), (1, 1)],
    [(1, 0), (0, 0), (0, 1), (1, 1)],
    [(0, 0), (1, 0), (1, 1), (0, 1)],
    [(1, 0), (0, 0), (1, 1), (0, 1)],
]

TWO_ORDERS = [
    [(0, 0), (1, 0)],
    [(1, 0), (0, 0)],
]


def final_balance(order, make_steps):
    """Return the balance of a new account of 100 after the steps of the two
    withdrawals have been done in the given order. make_steps is withdrawal
    or whole_withdrawal.

    >>> final_balance(SIX_ORDERS[0], withdrawal)
    65
    >>> final_balance(SIX_ORDERS[2], withdrawal)
    75
    >>> final_balance(TWO_ORDERS[1], whole_withdrawal)
    65
    """
    account = Account(100)
    steps = [make_steps(account, amount) for amount in AMOUNTS]
    for person, step in order:
        steps[person][step]()
    return account.balance


def in_words(order, names):
    """Return an order as a text. names holds the name of each step.

    >>> in_words([(0, 0), (1, 0)], ["reads", "writes"])
    'Peter reads, Paul reads'
    """
    return ", ".join([PEOPLE[person] + " " + names[step] for person, step in order])


# ----- the second view: a stream of states -----

def balances(balance, amounts):
    """Return the stream of the balances of an account: the balance at the
    start, and the balance after each amount of the stream amounts has
    been withdrawn.

    >>> take(balances(100, stream(10, lambda: stream(25, lambda: empty_stream))), 5)
    [100, 90, 65]
    """
    if amounts is empty_stream:
        return stream(balance, lambda: empty_stream)
    return stream(balance, lambda: balances(balance - stream_first(amounts),
                                            stream_rest(amounts)))


def take(s, n):
    """Return a list of the first n items of the stream s, or of all its
    items if there are fewer.

    >>> take(stream(1, lambda: stream(2, lambda: empty_stream)), 5)
    [1, 2]
    """
    result = []
    while n > 0 and s is not empty_stream:
        result.append(stream_first(s))
        s = stream_rest(s)
        n = n - 1
    return result


print("One person: the object and the stream")
account = Account(100)
print("  the object after each withdrawal:", account.withdraw(10), account.withdraw(25))
print("  the object now:", account.balance, "  (the 100 and the 90 are gone)")
amounts = stream(10, lambda: stream(25, lambda: empty_stream))
history = balances(100, amounts)
print("  the stream:", take(history, 5), "  (the whole history is one value)")

print()
print("Two people, one object: a withdrawal is a read and a write")
for order in SIX_ORDERS:
    words = in_words(order, ["reads", "writes"])
    print(f"  {words:52s} {final_balance(order, withdrawal):3d}")
results = [final_balance(order, withdrawal) for order in SIX_ORDERS]
print("  right in", results.count(65), "of", len(results), "orders")

print()
print("The same, when a withdrawal is one step that nobody can get between")
for order in TWO_ORDERS:
    words = in_words(order, ["withdraws"])
    print(f"  {words:52s} {final_balance(order, whole_withdrawal):3d}")

print()
print("Two people, one stream: the amounts must be merged, in some order")
peter_first = stream(10, lambda: stream(25, lambda: empty_stream))
paul_first = stream(25, lambda: stream(10, lambda: empty_stream))
print("  Peter first:", take(balances(100, peter_first), 5))
print("  Paul first: ", take(balances(100, paul_first), 5))
print("  Both are possible histories. The streams of Peter and of Paul do not say")
print("  which of the two happened. Only the order in which they came does.")
