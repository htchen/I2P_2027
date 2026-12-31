# Week 11 Practice - Problem 14 - Intermediate (about 20 minutes)
# Check the examples:  python3 -m doctest p14_a_bank_of_accounts.py

"""
# A Bank of Accounts

The classes `Account` and `CheckingAccount` below are the accounts of the
lecture. A withdrawal returns the new balance, or the string
`"Insufficient funds"` when it is refused, and then nothing has changed.
A checking account charges a fee of 1 for every withdrawal.

Write the class `Bank`, an object that holds accounts under the names of
their holders.

- `Bank()` makes a bank without accounts.
- `bank.add(name, account)` puts the account, an object, into the bank
  under the name and returns `True`. If the bank has an account under
  that name already, nothing changes and the method returns `False`.
- `bank.balance(name)` returns the balance of the account of that name,
  or the string `"No account"`.
- `bank.transfer(source, target, amount)` takes the amount out of the
  account of the name `source` and puts it into the account of the name
  `target`, and returns `True`. If one of the two names has no account,
  or if the withdrawal is refused, nothing changes at all and the method
  returns `False`. A transfer from an account to itself is carried out
  like any other.
- `bank.total()` returns the sum of the balances of all the accounts.
- `bank.holders(amount)` returns a list of the names whose accounts hold
  at least that amount, in alphabetical order.

The bank keeps the account objects themselves, and no copies or numbers
of its own: a deposit that somebody makes on an account directly must be
seen by the bank. And the bank does not ask what kind of account it has.
It uses `withdraw` and `deposit`, so that every account follows its own
rules: a transfer of 30 out of a checking account takes 31 from it and
brings 30 to the other account.

The hidden tests also use kinds of accounts that are not in this file,
with rules of their own for a withdrawal. Every account has the attribute
`balance` and the methods `deposit` and `withdraw`, and a withdrawal that
is refused returns `"Insufficient funds"` and changes nothing.

## Restrictions

- Do not use `isinstance`.
- Do not use `type`.
"""


class Account:
    """A bank account with a balance."""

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


class CheckingAccount(Account):
    """An account that charges a fee for every withdrawal."""
    fee = 1

    def withdraw(self, amount):
        return Account.withdraw(self, amount + self.fee)


class Bank:
    """Accounts under the names of their holders.

    >>> bank = Bank()
    >>> ann = Account(100)
    >>> bank.add("ann", ann), bank.add("bob", CheckingAccount(50))
    (True, True)
    >>> bank.add("ann", Account(5))
    False
    >>> bank.transfer("bob", "ann", 30)
    True
    >>> bank.balance("ann"), bank.balance("bob"), bank.balance("cy")
    (130, 19, 'No account')
    >>> bank.transfer("bob", "ann", 19), bank.transfer("ann", "cy", 10)
    (False, False)
    >>> ann.deposit(1)
    131
    >>> bank.total(), bank.holders(20)
    (150, ['ann'])
    """

    def __init__(self):
        "*** YOUR CODE HERE ***"

    def add(self, name, account):
        """Put the account into the bank under the name."""
        "*** YOUR CODE HERE ***"

    def balance(self, name):
        """Return the balance of the account of the name."""
        "*** YOUR CODE HERE ***"

    def transfer(self, source, target, amount):
        """Move the amount from one account to another, or change nothing."""
        "*** YOUR CODE HERE ***"

    def total(self):
        """Return the sum of the balances of all the accounts."""
        "*** YOUR CODE HERE ***"

    def holders(self, amount):
        """Return the names whose accounts hold at least the amount."""
        "*** YOUR CODE HERE ***"
