# Week 11 Practice - Problem 6 - Standard (about 15 minutes)
# Check the examples:  python3 -m doctest p06_a_joint_account.py

"""
# A Joint Account

The function `make_account` below makes an account that is protected by a
password. The account is a function of two arguments, a message and a
password: `acc("withdraw", "sesame")` returns the function that withdraws,
and `acc("withdraw", "sesame")(30)` withdraws 30. With a wrong password,
every message is answered by a function that returns the string
`"Incorrect password"` and does nothing else.

Two people want to use one account, each with a password of their own.
Write `make_joint(account, password, new_password)`.

- If `password` is the password of `account`, the result is a second way
  into the same account: a function that takes a message and a password,
  as `account` does, and that accepts `new_password` and no other
  password. There is still one balance: a deposit through one of the two
  is seen through the other. The first way keeps working with its own
  password.
- If `password` is not the password of `account`, `make_joint` returns the
  string `"Incorrect password"`.

`make_joint` must not change the balance of the account, and it must work
on the result of `make_joint` as well: an account can be shared again.
Do not change `make_account`.
"""


def make_account(balance, password):
    """Return an account that is protected by a password.

    >>> acc = make_account(100, "sesame")
    >>> acc("withdraw", "sesame")(30)
    70
    >>> acc("deposit", "open up")(50)
    'Incorrect password'
    >>> acc("balance", "sesame")()
    70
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

    def get_balance():
        return balance

    def refuse(amount=0):
        return "Incorrect password"

    def dispatch(message, word):
        if word != password:
            return refuse
        if message == "deposit":
            return deposit
        if message == "withdraw":
            return withdraw
        if message == "balance":
            return get_balance
        assert False, "Unknown request: " + message

    return dispatch


def make_joint(account, password, new_password):
    """Return a second way into the account, which accepts new_password.

    >>> peter = make_account(100, "sesame")
    >>> paul = make_joint(peter, "sesame", "rosebud")
    >>> paul("withdraw", "rosebud")(30)
    70
    >>> peter("deposit", "sesame")(5)
    75
    >>> paul("balance", "rosebud")()
    75
    >>> paul("withdraw", "sesame")(10)
    'Incorrect password'
    >>> make_joint(peter, "rosebud", "tulip")
    'Incorrect password'
    """
    "*** YOUR CODE HERE ***"
