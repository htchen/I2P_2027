"""Week 11 example: classes, instances, and where an attribute is found.

A class says what all its instances share: the methods, and the attributes
that are bound in the body of the class. __init__ gives every instance the
attributes of its own. A subclass says only what is different.

Run this file:    python3 account_classes.py

Before you run it: a and b are two accounts. The program runs
Account.interest = 0.05 and then a.interest = 0.10. What are a.interest,
b.interest, and Account.interest after these two assignments?
"""


class Account:
    """A bank account with a balance. All accounts earn the same interest.

    >>> acc = Account(100)
    >>> acc.deposit(50)
    150
    >>> acc.withdraw(30)
    120
    >>> acc.withdraw(500)
    'Insufficient funds'
    >>> acc.balance
    120
    """
    interest = 0.02
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, amount):
        self.balance = self.balance + amount
        return self.balance
    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds"
        self.balance = self.balance - amount
        return self.balance
    def add_interest(self):
        return self.deposit(self.balance * self.interest)


class CheckingAccount(Account):
    """An account that charges a fee for every withdrawal.

    >>> ch = CheckingAccount(100)
    >>> ch.withdraw(30)
    69
    >>> ch.deposit(1)
    70
    """
    fee = 1
    def withdraw(self, amount):
        return Account.withdraw(self, amount + self.fee)


class LimitedAccount(Account):
    """An account that gives out at most a fixed amount at a time.

    A variation: the subclass has an __init__ of its own, which lets the
    base class do its part and then adds one attribute.

    >>> lim = LimitedAccount(1000, 200)
    >>> lim.withdraw(500)
    'Over the limit'
    >>> lim.withdraw(200)
    800
    >>> lim.limit, lim.balance
    (200, 800)
    """
    def __init__(self, balance, limit):
        Account.__init__(self, balance)
        self.limit = limit
    def withdraw(self, amount):
        if amount > self.limit:
            return "Over the limit"
        return Account.withdraw(self, amount)


class Ticket:
    """A numbered ticket. The first ticket has the number 1, the next one
    the number 2, and so on.

    A variation: a class attribute that all instances share on purpose.
    __init__ assigns to Ticket.issued, the attribute of the class. The
    assignment self.issued = ... would make an attribute of one instance.

    >>> Ticket.issued = 0
    >>> first, second = Ticket(), Ticket()
    >>> first.number, second.number, Ticket.issued
    (1, 2, 2)
    """
    issued = 0
    def __init__(self):
        Ticket.issued = Ticket.issued + 1
        self.number = Ticket.issued


def pay_all(accounts, amount):
    """Withdraw the amount from every account. Return the list of what the
    withdrawals returned.

    >>> pay_all([Account(50), CheckingAccount(50), LimitedAccount(50, 10)], 20)
    [30, 29, 'Over the limit']
    """
    return [account.withdraw(amount) for account in accounts]


print("One class, two instances")
a = Account(100)
b = Account(100)
a.withdraw(30)
print("  a.balance, b.balance:", a.balance, b.balance)
print("  a.withdraw(20), and then the same call written as Account.withdraw(a, 20):",
      a.withdraw(20), Account.withdraw(a, 20))

print()
print("Where an attribute is found")
print("  at first:                   ", a.interest, b.interest, Account.interest)
Account.interest = 0.05
print("  after Account.interest = 0.05:", a.interest, b.interest, Account.interest)
a.interest = 0.10
print("  after a.interest = 0.10:      ", a.interest, b.interest, Account.interest)
print("  a has its own attribute now, and b still finds the one of the class.")

print()
print("A method that remembers its object")
take = b.withdraw
print("  take = b.withdraw, then take(10), take(10):", take(10), take(10))
print("  b.balance:", b.balance)

print()
print("Subclasses")
ch = CheckingAccount(100)
lim = LimitedAccount(100, 25)
print("  ch.withdraw(30):", ch.withdraw(30), "  lim.withdraw(30):", lim.withdraw(30))
print("  ch.deposit comes from Account:", ch.deposit(1))
print("  isinstance(ch, Account):", isinstance(ch, Account),
      "  isinstance(a, CheckingAccount):", isinstance(a, CheckingAccount))
print("  pay_all sends the same message to accounts of three kinds:",
      pay_all([Account(50), CheckingAccount(50), LimitedAccount(50, 10)], 20))

print()
print("A class attribute that is shared on purpose")
tickets = [Ticket(), Ticket(), Ticket()]
print("  numbers:", [ticket.number for ticket in tickets], "  issued:", Ticket.issued)
