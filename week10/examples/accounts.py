"""Week 10 example: functions that remember.

A function that is defined inside another function can change the names of
the enclosing frame with nonlocal. The frame then keeps a state between the
calls: a balance, a count, a history.

Run this file:    python3 accounts.py

Before you run it: w1 and w2 below come from two calls of make_withdraw,
and w3 is a second name for w1. After w1(30) and w3(30), what does w2(30)
return?
"""


def make_withdraw(balance):
    """Return a function that takes an amount from the balance and returns
    the new balance.

    >>> withdraw = make_withdraw(100)
    >>> withdraw(30)
    70
    >>> withdraw(30)
    40
    >>> withdraw(50)
    'Insufficient funds'
    """
    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return "Insufficient funds"
        balance = balance - amount
        return balance
    return withdraw


def make_account(balance):
    """Return two functions, deposit and withdraw, that share one balance.

    >>> deposit, withdraw = make_account(100)
    >>> withdraw(30)
    70
    >>> deposit(50)
    120
    """
    def deposit(amount):
        nonlocal balance
        balance = balance + amount
        return balance
    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return "Insufficient funds"
        balance = balance - amount
        return balance
    return deposit, withdraw


def make_counter():
    """Return a function that counts its own calls.

    >>> count = make_counter()
    >>> count(), count(), count()
    (1, 2, 3)
    >>> other = make_counter()
    >>> other(), count()
    (1, 4)
    """
    calls = 0
    def counter():
        nonlocal calls
        calls = calls + 1
        return calls
    return counter


def make_logged_account(balance):
    """Return three functions of one account: deposit, withdraw, and
    history. The call history() returns a list of all the changes so far.

    A variation: the frame keeps a list besides the balance. The list is
    changed with append, and append needs no nonlocal: it changes the
    object and leaves the name as it is.

    >>> deposit, withdraw, history = make_logged_account(100)
    >>> withdraw(30), deposit(5), withdraw(500)
    (70, 75, 'Insufficient funds')
    >>> history()
    [('withdraw', 30), ('deposit', 5)]
    """
    log = []
    def deposit(amount):
        nonlocal balance
        balance = balance + amount
        log.append(("deposit", amount))
        return balance
    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return "Insufficient funds"
        balance = balance - amount
        log.append(("withdraw", amount))
        return balance
    def history():
        return log[:]
    return deposit, withdraw, history


def make_limited(f, limit):
    """Return a function that works as the function f of one argument for
    its first limit calls and returns "No calls left" after that.

    A variation: state around a function that somebody else has written.

    >>> shout = make_limited(lambda word: word.upper() + "!", 2)
    >>> shout("one"), shout("two"), shout("three")
    ('ONE!', 'TWO!', 'No calls left')
    """
    def limited(x):
        nonlocal limit
        if limit == 0:
            return "No calls left"
        limit = limit - 1
        return f(x)
    return limited


print("One withdraw function")
withdraw = make_withdraw(100)
print("  withdraw(30) three times:", withdraw(30), withdraw(30), withdraw(30))
print("  the same call, three values: the balance is in the frame of make_withdraw")

print()
print("Every call of the maker has its own state")
w1 = make_withdraw(100)
w2 = make_withdraw(100)
w3 = w1
print("  w1(30):", w1(30))
print("  w3(30):", w3(30), " (w3 is the same function as w1)")
print("  w2(30):", w2(30), " (w2 has a balance of its own)")
print("  w1 is w3:", w1 is w3, "  w1 is w2:", w1 is w2)

print()
print("Two functions, one balance")
deposit, withdraw = make_account(100)
print("  withdraw(30), deposit(50), withdraw(100):",
      withdraw(30), deposit(50), withdraw(100))

print()
print("A balance and a history")
deposit, withdraw, history = make_logged_account(100)
withdraw(30)
deposit(5)
withdraw(500)
print("  history():", history())
copy = history()
copy.append("forged")
print("  after a caller changed its copy:", history())

print()
print("State around another function")
double = make_limited(lambda x: 2 * x, 3)
print("  five calls of a function limited to three:", [double(k) for k in range(1, 6)])
