# Week 11 Practice — Objects and Closures

20 ungraded problems. Work on as many as you can; the examinations use problems of the same style and the same four levels.

## How to work on a problem

1. Open the starter file and read the statement at the top.
2. Replace `"*** YOUR CODE HERE ***"` with your own code. Use only the Python features introduced in the lectures so far.
3. Run the examples in the docstrings:

   ```sh
   python3 -m doctest p01_a_counter_that_takes_messages.py
   ```

   No output means that every example passed. Add `-v` to see each example.

The examples are only examples. The online judge runs more tests in four groups: basic inputs, general cases, edge cases, and advanced cases (larger inputs or efficiency).

Three rules hold for every problem, here and in the examinations:

- A function *returns* its result. It prints nothing, unless the problem asks for output.
- The type of a result matters: `4` and `4.0` are different results.
- **Restrictions** are part of the problem. A solution that breaks one receives no credit, even if its results are correct.

## Problems

| # | Problem | Level | Minutes | File |
|---|---------|-------|---------|------|
| 1 | [A Counter That Takes Messages](#p01-a-counter-that-takes-messages) | Fundamental | 8 | [`p01_a_counter_that_takes_messages.py`](p01_a_counter_that_takes_messages.py) |
| 2 | [A Water Tank](#p02-a-water-tank) | Fundamental | 8 | [`p02_a_water_tank.py`](p02_a_water_tank.py) |
| 3 | [Money That Displays Itself](#p03-money-that-displays-itself) | Fundamental | 8 | [`p03_money_that_displays_itself.py`](p03_money_that_displays_itself.py) |
| 4 | [A Gradebook](#p04-a-gradebook) | Fundamental | 8 | [`p04_a_gradebook.py`](p04_a_gradebook.py) |
| 5 | [Fix the Team](#p05-fix-the-team) | Fundamental | 8 | [`p05_fix_the_team.py`](p05_fix_the_team.py) |
| 6 | [A Joint Account](#p06-a-joint-account) | Standard | 15 | [`p06_a_joint_account.py`](p06_a_joint_account.py) |
| 7 | [Gaussian Integers](#p07-gaussian-integers) | Standard | 15 | [`p07_gaussian_integers.py`](p07_gaussian_integers.py) |
| 8 | [A Stack That Knows Its Minimum](#p08-a-stack-that-knows-its-minimum) | Standard | 15 | [`p08_a_stack_that_knows_its_minimum.py`](p08_a_stack_that_knows_its_minimum.py) |
| 9 | [Reversing a Linked List in Place](#p09-reversing-a-linked-list-in-place) | Standard | 15 | [`p09_reversing_a_linked_list_in_place.py`](p09_reversing_a_linked_list_in_place.py) |
| 10 | [Find and Fix: a Queue](#p10-find-and-fix-a-queue) | Standard | 15 | [`p10_find_and_fix_a_queue.py`](p10_find_and_fix_a_queue.py) |
| 11 | [Two Clocks, One Table](#p11-two-clocks-one-table) | Standard | 15 | [`p11_two_clocks_one_table.py`](p11_two_clocks_one_table.py) |
| 12 | [A Cycle in a Linked List](#p12-a-cycle-in-a-linked-list) | Intermediate | 20 | [`p12_a_cycle_in_a_linked_list.py`](p12_a_cycle_in_a_linked_list.py) |
| 13 | [A Tree of Prefixes](#p13-a-tree-of-prefixes) | Intermediate | 20 | [`p13_a_tree_of_prefixes.py`](p13_a_tree_of_prefixes.py) |
| 14 | [Expressions as Objects](#p14-expressions-as-objects) | Intermediate | 20 | [`p14_expressions_as_objects.py`](p14_expressions_as_objects.py) |
| 15 | [A Bank of Accounts](#p15-a-bank-of-accounts) | Intermediate | 20 | [`p15_a_bank_of_accounts.py`](p15_a_bank_of_accounts.py) |
| 16 | [Derivatives from a Table](#p16-derivatives-from-a-table) | Intermediate | 25 | [`p16_derivatives_from_a_table.py`](p16_derivatives_from_a_table.py) |
| 17 | [Classes Made of Dictionaries](#p17-classes-made-of-dictionaries) | Challenging | 30 | [`p17_classes_made_of_dictionaries.py`](p17_classes_made_of_dictionaries.py) |
| 18 | [A Deque](#p18-a-deque) | Challenging | 30 | [`p18_a_deque.py`](p18_a_deque.py) |
| 19 | [Write the Tests: A Car Park](#p19-write-the-tests-a-car-park) | Standard | 15 | [`p19_write_the_tests_a_car_park.py`](p19_write_the_tests_a_car_park.py) |
| 20 | [Read and Judge: Booking a Room](#p20-read-and-judge-booking-a-room) | Standard | 15 | [`p20_read_and_judge_booking_a_room.py`](p20_read_and_judge_booking_a_room.py) |

---

## P01. A Counter That Takes Messages

*Fundamental · about 8 minutes · [`p01_a_counter_that_takes_messages.py`](p01_a_counter_that_takes_messages.py)*

A machine at the door of an office hands out numbered tickets. Write
`make_tickets(start)`. It returns the counter of such a machine: a
function that takes one message, a string, and answers it.

- `"next"`: the counter returns its number and then moves on to the next
  one. The first answer is `start`, the second is `start + 1`, and so on.
- `"peek"`: the counter returns the number that the message `"next"` would
  get now, and stays where it is.
- `"reset"`: the counter goes back to `start` and returns the number of
  times that `"next"` was answered since the counter was made or last
  reset.
- Any other message is answered with the string `"Unknown request"`, and
  nothing changes.

Every counter has a state of its own.

```python
def make_tickets(start):
    """Return a counter that begins at start: a function that answers the
    messages "next", "peek", and "reset".

    >>> counter = make_tickets(7)
    >>> counter("next")
    7
    >>> counter("next")
    8
    >>> counter("peek")
    9
    >>> counter("peek")
    9
    >>> counter("reset")
    2
    >>> counter("next")
    7
    >>> counter("jump")
    'Unknown request'
    """
    "*** YOUR CODE HERE ***"
```

---

## P02. A Water Tank

*Fundamental · about 8 minutes · [`p02_a_water_tank.py`](p02_a_water_tank.py)*

Write the class `Tank`. A tank holds water, up to its capacity. Both
numbers are whole litres.

- `Tank(capacity)` makes an empty tank. It has two attributes: `capacity`,
  the number that was given, and `level`, the number of litres in the tank,
  which is 0 at first.
- `tank.fill(litres)` pours that many litres into the tank. The tank takes
  what fits, and the rest runs over. The method returns the number of
  litres that ran over, which is 0 if everything fitted.
- `tank.drain(litres)` takes that many litres out of the tank, or all the
  water if the tank holds less. The method returns the number of litres
  that came out.
- `tank.is_full()` returns `True` if the tank holds as much as its
  capacity, and `False` otherwise.

The arguments of `fill` and `drain` are never negative. Every tank has a
level of its own.

```python
class Tank:
    """A tank that holds water, up to its capacity.

    >>> tank = Tank(50)
    >>> tank.fill(30)
    0
    >>> tank.level
    30
    >>> tank.fill(30)
    10
    >>> tank.level, tank.is_full()
    (50, True)
    >>> tank.drain(20)
    20
    >>> tank.drain(100)
    30
    >>> tank.level, tank.capacity, tank.is_full()
    (0, 50, False)
    """

    def __init__(self, capacity):
        "*** YOUR CODE HERE ***"

    def fill(self, litres):
        """Pour litres into the tank. Return what ran over."""
        "*** YOUR CODE HERE ***"

    def drain(self, litres):
        """Take litres out of the tank. Return what came out."""
        "*** YOUR CODE HERE ***"

    def is_full(self):
        """Return True if the tank holds as much as its capacity."""
        "*** YOUR CODE HERE ***"
```

---

## P03. Money That Displays Itself

*Fundamental · about 8 minutes · [`p03_money_that_displays_itself.py`](p03_money_that_displays_itself.py)*

Write the class `Money` for amounts of money in dollars and cents.

- `Money(dollars, cents)` makes an amount. Both numbers are whole numbers
  that are not negative. An object keeps its amount in two attributes:
  `dollars`, and `cents`, which is always between 0 and 99. So
  `Money(1, 250)` has `dollars` 3 and `cents` 50.
- The display of an amount is the expression that makes it, with the
  cents between 0 and 99: `Money(1, 250)` is displayed as `Money(3, 50)`.
- `print` shows an amount as a price: a dollar sign, the dollars, a point,
  and the cents with two digits, as in `$3.50` and `$12.05`.
- Two amounts are equal if they are the same amount of money.
- `a.plus(b)` returns a new amount, the sum of the amounts `a` and `b`.
  The amounts `a` and `b` stay as they are.

```python
class Money:
    """An amount of money in dollars and cents.

    >>> price = Money(1, 250)
    >>> price
    Money(3, 50)
    >>> price.dollars, price.cents
    (3, 50)
    >>> print(price)
    $3.50
    >>> print(Money(12, 5))
    $12.05
    >>> Money(0, 100) == Money(1, 0)
    True
    >>> Money(1, 0) == Money(1, 1)
    False
    >>> Money(2, 80).plus(Money(0, 45))
    Money(3, 25)
    >>> [price, Money(0, 7)]
    [Money(3, 50), Money(0, 7)]
    """

    def __init__(self, dollars, cents):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def __str__(self):
        "*** YOUR CODE HERE ***"

    def __eq__(self, other):
        "*** YOUR CODE HERE ***"

    def plus(self, other):
        """Return the sum of this amount and the other amount."""
        "*** YOUR CODE HERE ***"
```

---

## P04. A Gradebook

*Fundamental · about 8 minutes · [`p04_a_gradebook.py`](p04_a_gradebook.py)*

Write the class `Gradebook`, which keeps the scores of the students of a
course.

- `Gradebook()` makes a gradebook with no scores.
- `book.record(student, score)` writes down one more score of a student.
  The student is a string, and the score is a number. It returns `None`.
- `book.scores(student)` returns a list of the scores of that student, in
  the order in which they were recorded. For a student with no scores it
  is the empty list. The list is a new list each time: a caller who
  changes it does not change the gradebook.
- `book.average(student)` returns the average of the scores of that
  student, and 0 for a student with no scores.
- `book.students()` returns a list of the students who have at least one
  score, in alphabetical order.

Every gradebook has scores of its own.

```python
class Gradebook:
    """The scores of the students of a course.

    >>> book = Gradebook()
    >>> book.record("Mei", 80)
    >>> book.record("Ana", 70)
    >>> book.record("Mei", 95)
    >>> book.scores("Mei")
    [80, 95]
    >>> book.average("Mei")
    87.5
    >>> book.students()
    ['Ana', 'Mei']
    >>> book.scores("Tom"), book.average("Tom")
    ([], 0)
    >>> other = Gradebook()
    >>> other.students()
    []
    """

    def __init__(self):
        "*** YOUR CODE HERE ***"

    def record(self, student, score):
        """Write down one more score of the student."""
        "*** YOUR CODE HERE ***"

    def scores(self, student):
        """Return a new list of the scores of the student."""
        "*** YOUR CODE HERE ***"

    def average(self, student):
        """Return the average of the scores of the student, or 0."""
        "*** YOUR CODE HERE ***"

    def students(self):
        """Return the students with at least one score, in alphabetical order."""
        "*** YOUR CODE HERE ***"
```

---

## P05. Fix the Team

*Fundamental · about 8 minutes · [`p05_fix_the_team.py`](p05_fix_the_team.py)*

The class `Team` is meant to work as follows.

- `Team(name)` makes a team with that name and with no members. The
  attribute `name` holds the name, and the attribute `members` holds a
  list of the members, in the order in which they joined.
- `team.add(member)` adds a member to the team, unless the team has that
  member already.
- `team.size()` returns the number of members.

Every team has a list of members of its own, from the moment that it is
made: adding a member to one team must not change another team.

The class below has three mistakes. Find them and correct them. Change as
little as you can.

```python
class Team:
    """A team with a name and a list of members.

    >>> red = Team("Red")
    >>> blue = Team("Blue")
    >>> red.add("Ana")
    >>> red.add("Bo")
    >>> red.add("Ana")
    >>> red.members
    ['Ana', 'Bo']
    >>> red.size(), blue.size()
    (2, 0)
    >>> blue.members
    []
    >>> red.name, blue.name
    ('Red', 'Blue')
    """
    members = []

    def __init__(self, name):
        name = name

    def add(self, member):
        """Add a member, unless the team has that member already."""
        if member not in self.members:
            self.members.append(member)

    def size(self):
        """Return the number of members."""
        return len(members)
```

---

## P06. A Joint Account

*Standard · about 15 minutes · [`p06_a_joint_account.py`](p06_a_joint_account.py)*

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

```python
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
```

---

## P07. Gaussian Integers

*Standard · about 15 minutes · [`p07_gaussian_integers.py`](p07_gaussian_integers.py)*

A Gaussian integer is a complex number `a + bi` whose two parts `a` and
`b` are integers. The number `i` has the square -1, so the product of two
Gaussian integers is

    (a + bi)(c + di) = (ac - bd) + (ad + bc)i

Write the class `Gaussian`.

- `Gaussian(re, im)` makes the number `re + im·i`. The attributes `re` and
  `im` hold its two parts.
- The display of a number is the expression that makes it, as in
  `Gaussian(3, -2)`.
- Two numbers are equal if both their parts are equal.
- `x + y`, `x - y`, and `x * y` are the sum, the difference, and the
  product. Each returns a new number, and `x` and `y` stay as they are.
- `x.conjugate()` returns a new number with the same `re` and the
  opposite `im`.
- `x.norm()` returns the integer `re² + im²`.

**Restrictions**

- Do not import anything.
- Do not use `complex`.

```python
class Gaussian:
    """A complex number whose two parts are integers.

    >>> x = Gaussian(3, -2)
    >>> y = Gaussian(1, 4)
    >>> x
    Gaussian(3, -2)
    >>> x + y, x - y
    (Gaussian(4, 2), Gaussian(2, -6))
    >>> x * y
    Gaussian(11, 10)
    >>> Gaussian(0, 1) * Gaussian(0, 1) == Gaussian(-1, 0)
    True
    >>> x.conjugate(), x.norm()
    (Gaussian(3, 2), 13)
    >>> x * x.conjugate()
    Gaussian(13, 0)
    """

    def __init__(self, re, im):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def __eq__(self, other):
        "*** YOUR CODE HERE ***"

    def __add__(self, other):
        "*** YOUR CODE HERE ***"

    def __sub__(self, other):
        "*** YOUR CODE HERE ***"

    def __mul__(self, other):
        "*** YOUR CODE HERE ***"

    def conjugate(self):
        """Return the number with the same re and the opposite im."""
        "*** YOUR CODE HERE ***"

    def norm(self):
        """Return re squared plus im squared."""
        "*** YOUR CODE HERE ***"
```

---

## P08. A Stack That Knows Its Minimum

*Standard · about 15 minutes · [`p08_a_stack_that_knows_its_minimum.py`](p08_a_stack_that_knows_its_minimum.py)*

The class `Stack` below is a pile of items. `push` puts an item on top,
`pop` takes the top item off and returns it, `top` returns the top item
and leaves it there, and `size` returns the number of items.

Write the class `MinStack`, a kind of `Stack` for items that can be
compared with `<`. It has one more method.

- `stack.minimum()` returns the smallest item that is on the stack now.
  The item stays where it is.

`minimum` must not look through the items: `minimum`, `push`, and `pop`
must each take a number of steps that does not depend on how many items
the stack holds. So a `MinStack` has to remember more than a `Stack`
does, and it has to keep that up to date when an item is pushed or
popped. One way is a second list that holds, for every height of the
stack, the smallest item up to that height.

Rules:

- `MinStack` inherits from `Stack`, and it does not define `top` and
  `size` again.
- The `push` and the `pop` of `MinStack` call the `push` and the `pop` of
  `Stack` to do the work on the items, and add what a `MinStack` needs.
- Do not change `Stack`.

`minimum`, `pop`, and `top` are never called on an empty stack.

```python
class Stack:
    """A pile of items: the item that was pushed last is popped first."""

    def __init__(self):
        self.items = []

    def push(self, item):
        """Put the item on top of the stack."""
        self.items.append(item)

    def pop(self):
        """Take the top item off the stack and return it."""
        return self.items.pop()

    def top(self):
        """Return the top item, which stays on the stack."""
        return self.items[-1]

    def size(self):
        """Return the number of items."""
        return len(self.items)


class MinStack(Stack):
    """A stack that tells its smallest item in one step.

    >>> stack = MinStack()
    >>> stack.push(5)
    >>> stack.push(3)
    >>> stack.push(7)
    >>> stack.minimum()
    3
    >>> stack.pop(), stack.pop()
    (7, 3)
    >>> stack.minimum()
    5
    >>> stack.top(), stack.size()
    (5, 1)
    >>> isinstance(stack, Stack)
    True
    """

    def __init__(self):
        "*** YOUR CODE HERE ***"

    def push(self, item):
        """Put the item on top of the stack."""
        "*** YOUR CODE HERE ***"

    def pop(self):
        """Take the top item off the stack and return it."""
        "*** YOUR CODE HERE ***"

    def minimum(self):
        """Return the smallest item on the stack."""
        "*** YOUR CODE HERE ***"
```

---

## P09. Reversing a Linked List in Place

*Standard · about 15 minutes · [`p09_reversing_a_linked_list_in_place.py`](p09_reversing_a_linked_list_in_place.py)*

The class `Link` below is the linked list of the lecture: a link has a
first item and the rest of the list, and the empty list is `Link.empty`.

Write `reverse_in_place(s)`. It reverses the linked list `s` by changing
the `rest` of its links, and it returns the reversed list: the link that
was the last one is the first one now. For the empty list it returns
`Link.empty`.

The function makes no new link, and it leaves the `first` of every link
as it is. After the call the same links hold the same items, and only
the order of the links has changed.

A list can have thousands of links. So the function uses a loop and no
recursion, and it does not put the links or the items into a Python
list: a few names are enough.

**Restrictions**

- Do not use recursion; no function may call itself.
- Do not use a list, a tuple, a dictionary, or a set, nor a function that makes one: build the structure from objects of your own classes. An assignment to several names at once, such as `a, b = b, a`, is allowed.

```python
class Link:
    """A linked list: a first item and the rest of the list."""
    empty = ()

    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest

    def __repr__(self):
        if self.rest is Link.empty:
            return f"Link({repr(self.first)})"
        return f"Link({repr(self.first)}, {repr(self.rest)})"


def reverse_in_place(s):
    """Reverse the linked list s by changing its links. Return the new first link.

    >>> s = Link(1, Link(2, Link(3)))
    >>> last = s.rest.rest
    >>> t = reverse_in_place(s)
    >>> t
    Link(3, Link(2, Link(1)))
    >>> t is last
    True
    >>> s
    Link(1)
    >>> reverse_in_place(Link.empty) is Link.empty
    True
    """
    "*** YOUR CODE HERE ***"
```

---

## P10. Find and Fix: a Queue

*Standard · about 15 minutes · [`p10_find_and_fix_a_queue.py`](p10_find_and_fix_a_queue.py)*

The class `Queue` is supposed to be the queue of the lecture. The
attribute `front` is the first link of a linked list with the items of
the queue, in the order in which they came, and `rear` is the last link
of that list. `enqueue` adds an item at the rear, and `dequeue` removes
the item at the front and returns it.

```python
class Queue:
    def __init__(self):
        self.front = Link.empty
        self.rear = Link.empty

    def is_empty(self):
        return self.front is Link.empty

    def enqueue(self, item):
        link = Link(item)
        if self.rear is Link.empty:
            self.front = link
        else:
            self.rear.rest = link
        self.rear = link

    def dequeue(self):
        item = self.front.first
        self.front = self.front.rest
        return item
```

For many series of operations the class does what it should. For others
it loses an item. Do two things.

1. Bind the name `counterexample` to a list of at most 6 steps for which
   this class goes wrong. A step is an integer, which is enqueued, or the
   string `"dequeue"`. The steps are carried out on a new queue, and they
   must never dequeue from a queue that has no items at that moment. The
   class goes wrong if a `dequeue` returns another item than it should or
   stops with an error, or if `is_empty()` gives the wrong answer after
   the last step.
2. Correct the class `FixedQueue` below, which has the same mistake, so
   that it works for every series of operations. Keep the representation:
   `front` is the first link and, as long as the queue has items, `rear`
   is the last link. `enqueue` and `dequeue` must each take a fixed
   number of steps, whatever the length of the queue.

Do not change `Link`. The hidden tests never dequeue from an empty queue.

```python
class Link:
    """A linked list: a first item and the rest of the list."""
    empty = ()

    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest

    def __repr__(self):
        if self.rest is Link.empty:
            return f"Link({repr(self.first)})"
        return f"Link({repr(self.first)}, {repr(self.rest)})"


counterexample = [1, 2, "dequeue", 3, "dequeue", "dequeue"]


class FixedQueue:
    """A queue: items leave in the order in which they came.

    >>> q = FixedQueue()
    >>> q.enqueue("a")
    >>> q.dequeue()
    'a'
    >>> q.enqueue("b")
    >>> q.enqueue("c")
    >>> q.is_empty()
    False
    >>> q.front
    Link('b', Link('c'))
    >>> q.dequeue(), q.dequeue()
    ('b', 'c')
    >>> q.is_empty()
    True
    """

    def __init__(self):
        self.front = Link.empty
        self.rear = Link.empty

    def is_empty(self):
        """Return True if the queue has no items."""
        return self.front is Link.empty

    def enqueue(self, item):
        """Add the item at the rear."""
        link = Link(item)
        if self.rear is Link.empty:
            self.front = link
        else:
            self.rear.rest = link
        self.rear = link

    def dequeue(self):
        """Remove the item at the front and return it."""
        item = self.front.first
        self.front = self.front.rest
        return item
```

---

## P11. Two Clocks, One Table

*Standard · about 15 minutes · [`p11_two_clocks_one_table.py`](p11_two_clocks_one_table.py)*

A program keeps times of day. Its functions are in a table of operations,
as in the lecture: `put` enters the function for an operation and a kind
of data, and `apply_generic` finds the function that belongs to the tag of
a value and calls it with the contents of the value.

One kind of time is there already. A time of the kind `"clock"` is a pair
of hours and minutes, and `make_clock(7, 30)` is half past seven. The
table has the operations `"hours"` and `"minutes"` for this kind. The
functions `hours(time)`, `minutes(time)`, and `show(time)` work for every
kind of time that has these two entries.

Add a second kind of time and a new operation. Change nothing that is
given.

- A time of the kind `"count"` is one number, the minutes since midnight.
  `make_count(450)` returns half past seven as a time of this kind.
  `install_count()` enters the operations `"hours"` and `"minutes"` for
  this kind.
- The operation `"later"` takes a time and a number of minutes `k`, and
  returns the time `k` minutes later, as a time of the same kind. A day
  has 1440 minutes: after 23:59 comes 00:00. `k` may be negative, and it
  may be longer than a day. `install_later()` enters this operation for
  both kinds, and `later(time, k)` applies it to a time of any kind.

A function in the table takes the contents of a time, without the tag, and
then the other arguments of the operation.

Each hidden test empties the table, calls `install_clock()`,
`install_count()`, and `install_later()`, and then uses the table. Some
tests also enter a third kind of time, which you have not seen, and your
`later` must work for it. So `later` may not ask of which kind a time is.
It leaves that to the table.

```python
OPERATIONS = {}


def put(operation, tag, function):
    """Enter the function for an operation and a kind of data into the table."""
    OPERATIONS[(operation, tag)] = function


def get(operation, tag):
    """Return the function for an operation and a kind of data."""
    return OPERATIONS[(operation, tag)]


def attach_tag(tag, contents):
    """Return a tagged value: the tag, and the contents behind it."""
    return (tag, contents)


def type_tag(datum):
    """Return the tag of a tagged value."""
    return datum[0]


def contents(datum):
    """Return the contents of a tagged value."""
    return datum[1]


def apply_generic(operation, datum, *args):
    """Apply an operation to a tagged value: find the function for its kind
    in the table, and call it with the contents and the other arguments."""
    function = get(operation, type_tag(datum))
    return function(contents(datum), *args)


def make_clock(hours, minutes):
    """Return a time of the kind "clock": a pair of hours and minutes."""
    return attach_tag("clock", (hours, minutes))


def install_clock():
    """Enter the operations "hours" and "minutes" for the kind "clock"."""
    put("hours", "clock", lambda pair: pair[0])
    put("minutes", "clock", lambda pair: pair[1])


def hours(time):
    """Return the hours of a time of any kind, from 0 to 23."""
    return apply_generic("hours", time)


def minutes(time):
    """Return the minutes of a time of any kind, from 0 to 59."""
    return apply_generic("minutes", time)


def show(time):
    """Return a time of any kind as a text such as '07:30'."""
    return f"{hours(time):02d}:{minutes(time):02d}"


install_clock()


def make_count(total):
    """Return a time of the kind "count": the minutes since midnight.

    >>> make_count(450)
    ('count', 450)
    """
    "*** YOUR CODE HERE ***"


def install_count():
    """Enter the operations "hours" and "minutes" for the kind "count".

    >>> install_count()
    >>> hours(make_count(450)), minutes(make_count(450))
    (7, 30)
    >>> show(make_count(65)), show(make_clock(1, 5))
    ('01:05', '01:05')
    """
    "*** YOUR CODE HERE ***"


def install_later():
    """Enter the operation "later" for the kinds "clock" and "count".

    >>> install_count()
    >>> install_later()
    >>> get("later", "clock")((7, 30), 45)
    ('clock', (8, 15))
    >>> get("later", "count")(450, 45)
    ('count', 495)
    """
    "*** YOUR CODE HERE ***"


def later(time, k):
    """Return the time k minutes after a time of any kind, as a time of the
    same kind.

    >>> install_count()
    >>> install_later()
    >>> later(make_clock(7, 30), 45)
    ('clock', (8, 15))
    >>> later(make_count(450), 45)
    ('count', 495)
    >>> show(later(make_clock(23, 50), 20)), show(later(make_count(10), -20))
    ('00:10', '23:50')
    """
    "*** YOUR CODE HERE ***"
```

---

## P12. A Cycle in a Linked List

*Intermediate · about 20 minutes · [`p12_a_cycle_in_a_linked_list.py`](p12_a_cycle_in_a_linked_list.py)*

With an assignment to `rest`, a linked list can be made to run into
itself: the `rest` of its last link is one of its own links, and a walk
along the list never ends. Such a list has a cycle.

```
s:  1 → 2 → 3 → 4 → 5
            ↑       │        a cycle of 3 links
            └───────┘
```

Write two functions.

- `has_cycle(s)` returns `True` if the linked list `s` has a cycle, and
  `False` if a walk along `s` comes to `Link.empty`.
- `cycle_length(s)` returns the number of links in the cycle of `s`, and
  0 if `s` has no cycle.

Both functions work with a fixed amount of memory: a few names, and no
list, set, or dictionary of the links that were seen. They do not change
the list: not the links, and not the items, which can be anything and
which can be equal to one another. A list can have many thousands of
links, so the functions use loops and no recursion, and the number of
steps must grow no faster than the number of links: a few thousand steps
for a list of 1000 links, and not a million.

A hint: let two names walk along the list, one of them twice as fast as
the other.

**Restrictions**

- Do not use recursion; no function may call itself.
- Do not use a list, a tuple, a dictionary, or a set, nor a function that makes one: build the structure from objects of your own classes. An assignment to several names at once, such as `a, b = b, a`, is allowed.

```python
class Link:
    """A linked list: a first item and the rest of the list."""
    empty = ()

    def __init__(self, first, rest=empty):
        self.first = first
        self.rest = rest


def has_cycle(s):
    """Return True if the linked list s has a cycle.

    >>> s = Link(1, Link(2, Link(3, Link(4, Link(5)))))
    >>> has_cycle(s)
    False
    >>> s.rest.rest.rest.rest.rest = s.rest.rest
    >>> has_cycle(s)
    True
    >>> has_cycle(Link.empty)
    False
    """
    "*** YOUR CODE HERE ***"


def cycle_length(s):
    """Return the number of links in the cycle of s, or 0 if s has no cycle.

    >>> s = Link(1, Link(2, Link(3, Link(4, Link(5)))))
    >>> cycle_length(s)
    0
    >>> s.rest.rest.rest.rest.rest = s.rest.rest
    >>> cycle_length(s)
    3
    >>> one = Link("a")
    >>> one.rest = one
    >>> cycle_length(one)
    1
    """
    "*** YOUR CODE HERE ***"
```

---

## P13. A Tree of Prefixes

*Intermediate · about 20 minutes · [`p13_a_tree_of_prefixes.py`](p13_a_tree_of_prefixes.py)*

A collection of words can be kept in a tree in which every node stands
for the letters on the way from the root to it. Words with the same
beginning share the nodes of that beginning. Here is the tree for the
words `to`, `tea`, `ten`, and `in`. A star marks a node at which a word
ends.

```
(root)
├── t
│   ├── o *
│   └── e
│       ├── a *
│       └── n *
└── i
    └── n *
```

The class `Node` below is one node of such a tree. Its attribute
`children` is a dictionary from a letter to the node below it, and its
attribute `is_word` tells whether a word ends at the node. Write the
methods of the class `PrefixTree`, whose attribute `root` is the root of
the tree.

- `tree.add(word)` adds a word, a string of letters. It makes the nodes
  that the word needs and that are not there yet. Adding a word again
  changes nothing.
- `tree.contains(word)` returns `True` if the word was added. The
  beginning of a word is not a word, unless it was added itself.
- `tree.count_starting_with(prefix)` returns the number of words of the
  tree that begin with the prefix. A word begins with itself, and every
  word begins with the empty string.
- `tree.words()` returns a list of all the words of the tree in
  alphabetical order.

The empty string is a word that can be added too: it ends at the root.
Keep the words in the nodes of the tree and nowhere else. `contains` and
`count_starting_with` must not add nodes to the tree. Do not change
`Node`.

```python
class Node:
    """A node of the tree: the nodes below it, and whether a word ends here."""

    def __init__(self):
        self.children = {}
        self.is_word = False


# Define your helper functions here.


class PrefixTree:
    """A collection of words, kept as a tree of their beginnings.

    >>> tree = PrefixTree()
    >>> for word in ["to", "tea", "ten", "in"]:
    ...     tree.add(word)
    >>> tree.contains("tea"), tree.contains("te"), tree.contains("team")
    (True, False, False)
    >>> tree.count_starting_with("te"), tree.count_starting_with("x")
    (2, 0)
    >>> tree.count_starting_with("")
    4
    >>> tree.words()
    ['in', 'tea', 'ten', 'to']
    >>> sorted(tree.root.children), sorted(tree.root.children["t"].children)
    (['i', 't'], ['e', 'o'])
    """

    def __init__(self):
        self.root = Node()

    def add(self, word):
        """Add the word to the tree."""
        "*** YOUR CODE HERE ***"

    def contains(self, word):
        """Return True if the word was added to the tree."""
        "*** YOUR CODE HERE ***"

    def count_starting_with(self, prefix):
        """Return the number of words of the tree that begin with the prefix."""
        "*** YOUR CODE HERE ***"

    def words(self):
        """Return a list of all the words in alphabetical order."""
        "*** YOUR CODE HERE ***"
```

---

## P14. Expressions as Objects

*Intermediate · about 20 minutes · [`p14_expressions_as_objects.py`](p14_expressions_as_objects.py)*

In Week 9 an expression was a tuple, and one function, `deriv`, asked
every expression what kind it was. With objects it is the other way
round: every kind of expression is a class, and each class knows how to
do every operation for itself.

The classes `Expression` and `Number` below are complete. Write three
more classes in the same way.

- `Variable(name)` is a variable. Its name is a string.
- `Sum(left, right)` is the sum of two expressions.
- `Product(left, right)` is the product of two expressions.

Every class has these methods.

- The display of an expression is the Python expression that makes it,
  as in `Sum(Variable('x'), Number(3))`.
- `e.evaluate(env)` returns the value of the expression, a number. The
  dictionary `env` gives the value of every variable by its name.
- `e.deriv(var)` returns the derivative of the expression with respect to
  the variable whose name is `var`. The result is a new expression,
  built by these rules and not simplified:
  - the derivative of a number is `Number(0)`;
  - the derivative of a variable is `Number(1)` if its name is `var`,
    and `Number(0)` if it is not;
  - the derivative of `Sum(u, v)` is `Sum(du, dv)`;
  - the derivative of `Product(u, v)` is
    `Sum(Product(u, dv), Product(du, v))`.

  Here `du` and `dv` are the derivatives of `u` and `v`.

No method may ask what kind of expression it has in its hands: do not
use `isinstance` or `type`. A sum does not need to know what its two
parts are. It asks each of them for its value or for its derivative.

**Restrictions**

- Do not use `isinstance`.
- Do not use `type`.

```python
class Expression:
    """What all expressions share: the operators + and * build new expressions."""

    def __add__(self, other):
        return Sum(self, other)

    def __mul__(self, other):
        return Product(self, other)


class Number(Expression):
    """A number.

    >>> Number(3)
    Number(3)
    >>> Number(3).evaluate({"x": 5})
    3
    >>> Number(3).deriv("x")
    Number(0)
    """

    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Number({repr(self.value)})"

    def evaluate(self, env):
        return self.value

    def deriv(self, var):
        return Number(0)


class Variable(Expression):
    """A variable with a name.

    >>> x = Variable("x")
    >>> x
    Variable('x')
    >>> x.evaluate({"x": 5, "y": 7})
    5
    >>> x.deriv("x"), x.deriv("y")
    (Number(1), Number(0))
    """

    def __init__(self, name):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def evaluate(self, env):
        "*** YOUR CODE HERE ***"

    def deriv(self, var):
        "*** YOUR CODE HERE ***"


class Sum(Expression):
    """The sum of two expressions.

    >>> e = Sum(Variable("x"), Number(3))
    >>> e
    Sum(Variable('x'), Number(3))
    >>> e.evaluate({"x": 5})
    8
    >>> e.deriv("x")
    Sum(Number(1), Number(0))
    """

    def __init__(self, left, right):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def evaluate(self, env):
        "*** YOUR CODE HERE ***"

    def deriv(self, var):
        "*** YOUR CODE HERE ***"


class Product(Expression):
    """The product of two expressions.

    >>> e = Product(Number(2), Variable("x"))
    >>> e.evaluate({"x": 5})
    10
    >>> e.deriv("x")
    Sum(Product(Number(2), Number(1)), Product(Number(0), Variable('x')))
    >>> square = Variable("x") * Variable("x") + Number(1)
    >>> square
    Sum(Product(Variable('x'), Variable('x')), Number(1))
    >>> square.deriv("x").evaluate({"x": 3})
    6
    """

    def __init__(self, left, right):
        "*** YOUR CODE HERE ***"

    def __repr__(self):
        "*** YOUR CODE HERE ***"

    def evaluate(self, env):
        "*** YOUR CODE HERE ***"

    def deriv(self, var):
        "*** YOUR CODE HERE ***"
```

---

## P15. A Bank of Accounts

*Intermediate · about 20 minutes · [`p15_a_bank_of_accounts.py`](p15_a_bank_of_accounts.py)*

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

**Restrictions**

- Do not use `isinstance`.
- Do not use `type`.

```python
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
```

---

## P16. Derivatives from a Table

*Intermediate · about 25 minutes · [`p16_derivatives_from_a_table.py`](p16_derivatives_from_a_table.py)*

The function `deriv` of Week 9 holds every rule of differentiation:

```python
def deriv(e, var):
    if is_number(e):
        return 0
    if is_variable(e):
        return 1 if e == var else 0
    if is_sum(e):
        return make_sum(deriv(addend(e), var), deriv(augend(e), var))
    if is_product(e):
        return make_sum(
            make_product(multiplier(e), deriv(multiplicand(e), var)),
            make_product(deriv(multiplier(e), var), multiplicand(e)))
    if is_power(e):
        return make_product(
            make_product(exponent(e), make_power(base(e), exponent(e) - 1)),
            deriv(base(e), var))
    return error(f"deriv has no rule for {e}")
```

Whoever wants one more rule has to change this function. Take the rules
out of it and keep them in a table of operations. A compound expression
such as `("+", "x", 3)` is tagged data already: its operator is the tag,
and its operands are the contents. The functions `put` and `get` of the
lecture are given, and so are the functions on expressions and the three
constructors that simplify.

The table holds two operations, `"deriv"` and `"value"`, for every
operator. A function in the table is called a rule here. It takes two
arguments: the tuple of the operands of an expression, and the second
argument of the operation.

- `deriv(e, var)` returns the derivative of the expression `e` with respect
  to the variable `var`. It keeps the cases for a number and for a
  variable. For a compound expression it gets the rule
  `get("deriv", operator(e))` and returns what the rule returns for
  `operands(e)` and `var`.
- `value(e, env)` returns the value of the expression `e`. The dictionary
  `env` gives the value of every variable. The value of a number is the
  number. For a compound expression `value` gets the rule
  `get("value", operator(e))` and returns what it returns for
  `operands(e)` and `env`.
- `install_sums()` enters the two rules for the operator `"+"`,
  `install_products()` the two rules for `"*"`, and `install_powers()` the
  two rules for `"**"`. A sum and a product have two operands. A power has
  a base, which is an expression, and an exponent, which is a number.

Neither `deriv` nor `value` may name an operator. Each hidden test empties
the table and calls the three install functions. Some tests then enter
rules for an operator that you have not seen, or replace one of your
rules, and your `deriv` and `value` must follow the table.

The hidden tests do not look at the form of the result of `deriv`. They
compute its value for several values of `x` and `y`, so every expression
that is a correct derivative passes. The examples in the docstring of
`deriv` show what a solution returns that builds every expression with
the constructors.

```python
OPERATIONS = {}


def put(operation, tag, function):
    """Enter the function for an operation and a tag into the table."""
    OPERATIONS[(operation, tag)] = function


def get(operation, tag):
    """Return the function for an operation and a tag."""
    return OPERATIONS[(operation, tag)]


def is_number(e):
    """Return True if the expression e is a number."""
    return isinstance(e, (int, float))


def is_variable(e):
    """Return True if the expression e is a variable."""
    return isinstance(e, str)


def compound(op, *args):
    """Return the compound expression with the operator op and the operands args."""
    return (op,) + args


def operator(e):
    """Return the operator of the compound expression e."""
    return e[0]


def operands(e):
    """Return the tuple of the operands of the compound expression e."""
    return e[1:]


def make_sum(a, b):
    """Return the sum of the expressions a and b, in a simple form."""
    if a == 0:
        return b
    if b == 0:
        return a
    if is_number(a) and is_number(b):
        return a + b
    return compound("+", a, b)


def make_product(a, b):
    """Return the product of the expressions a and b, in a simple form."""
    if a == 0 or b == 0:
        return 0
    if a == 1:
        return b
    if b == 1:
        return a
    if is_number(a) and is_number(b):
        return a * b
    return compound("*", a, b)


def make_power(u, n):
    """Return the expression u to the power of the number n, in a simple form."""
    if n == 0:
        return 1
    if n == 1:
        return u
    if is_number(u):
        return u ** n
    return compound("**", u, n)


def deriv(e, var):
    """Return the derivative of the expression e with respect to the variable var.

    >>> install_sums()
    >>> install_products()
    >>> install_powers()
    >>> deriv(("+", ("**", "x", 2), ("*", 4, "x")), "x")
    ('+', ('*', 2, 'x'), 4)
    >>> deriv(("*", "x", "y"), "x")
    'y'
    >>> deriv(("**", ("+", "x", "y"), 3), "z")
    0
    """
    "*** YOUR CODE HERE ***"


def value(e, env):
    """Return the value of the expression e. The dictionary env gives the
    values of its variables.

    >>> install_sums()
    >>> install_products()
    >>> install_powers()
    >>> value(("+", ("**", "x", 2), ("*", 4, "x")), {"x": 3})
    21
    >>> value(("*", "x", ("+", "y", 1)), {"x": 2, "y": 5})
    12
    """
    "*** YOUR CODE HERE ***"


def install_sums():
    """Enter the rules for the derivative and for the value of a sum.

    >>> install_sums()
    >>> get("deriv", "+")(("x", "y"), "x")
    1
    >>> get("value", "+")((3, 4), {})
    7
    """
    "*** YOUR CODE HERE ***"


def install_products():
    """Enter the rules for the derivative and for the value of a product.

    >>> install_products()
    >>> get("deriv", "*")(("x", "y"), "x")
    'y'
    >>> get("value", "*")((3, 4), {})
    12
    """
    "*** YOUR CODE HERE ***"


def install_powers():
    """Enter the rules for the derivative and for the value of a power.

    >>> install_powers()
    >>> get("deriv", "**")(("x", 3), "x")
    ('*', 3, ('**', 'x', 2))
    >>> get("value", "**")((2, 5), {})
    32
    """
    "*** YOUR CODE HERE ***"
```

---

## P17. Classes Made of Dictionaries

*Challenging · about 30 minutes · [`p17_classes_made_of_dictionaries.py`](p17_classes_made_of_dictionaries.py)*

The class statement is a convenience. Everything that it does can be
done with dictionaries and functions, and doing it once by hand shows
how an attribute is found and how a method gets its `self`.

In this problem a class and an instance are plain dictionaries.

- A class is a dictionary with two keys: `"attributes"`, a dictionary of
  the attributes of the class by name, and `"base"`, its base class or
  `None`.
- An instance is a dictionary with two keys: `"attributes"`, a dictionary
  of the attributes of the instance itself, and `"class"`, its class.

Write four functions.

- `make_class(attributes, base=None)` returns a class with these
  attributes and this base class.
- `get(obj, name)` returns the value of the attribute `name` of `obj`,
  which is an instance or a class, by the rule of the lecture. For an
  instance it looks in the instance, then in its class, then in the base
  class of that class, and so on. For a class it begins in the class.
  When `obj` is an instance and the value is a function that was found
  in a class, the result is a bound method: a function that takes the
  remaining arguments and calls the function of the class with `obj` in
  front of them. In every other case the result is the value itself.
- `set_attribute(obj, name, value)` binds the name to the value in the
  attributes of `obj` itself, an instance or a class.
- `new(cls, *args)` returns a new instance of the class. If the class
  has an attribute `"__init__"`, of its own or from a base class, that
  function is called with the new instance and the arguments.

`callable(value)` is `True` if the value is a function. An attribute can
have any value, also `None` or 0. The hidden tests never ask for an
attribute that cannot be found. Do not use the class statement.

**Restrictions**

- Do not use the class statement.
- Do not use `type`.

```python
# Define your helper functions here.


def make_class(attributes, base=None):
    """Return a class with these attributes and this base class.

    >>> def init(self, balance):
    ...     set_attribute(self, "balance", balance)
    >>> def deposit(self, amount):
    ...     set_attribute(self, "balance", get(self, "balance") + amount)
    ...     return get(self, "balance")
    >>> Account = make_class({"__init__": init, "deposit": deposit, "interest": 0.02})
    >>> acc = new(Account, 100)
    >>> get(acc, "deposit")(20)
    120
    >>> get(acc, "balance"), get(acc, "interest")
    (120, 0.02)
    >>> acc["attributes"]
    {'balance': 120}
    >>> get(Account, "deposit") is deposit
    True
    >>> Savings = make_class({"interest": 0.05}, Account)
    >>> get(new(Savings, 7), "interest"), get(new(Savings, 7), "deposit")(1)
    (0.05, 8)
    """
    "*** YOUR CODE HERE ***"


def get(obj, name):
    """Return the value of the attribute name of obj, an instance or a class."""
    "*** YOUR CODE HERE ***"


def set_attribute(obj, name, value):
    """Bind the name to the value in the attributes of obj itself."""
    "*** YOUR CODE HERE ***"


def new(cls, *args):
    """Return a new instance of the class, after its __init__ has run."""
    "*** YOUR CODE HERE ***"
```

---

## P18. A Deque

*Challenging · about 30 minutes · [`p18_a_deque.py`](p18_a_deque.py)*

A deque (say "deck": a double-ended queue) is a sequence that takes items
and gives them back at both of its ends. Write the class `Deque`.

- `Deque()` makes an empty deque.
- `d.is_empty()` returns `True` if the deque has no items.
- `d.insert_front(item)` and `d.insert_rear(item)` add an item at the
  front or at the rear.
- `d.delete_front()` and `d.delete_rear()` remove the item at the front
  or at the rear and return it.
- `d.front()` and `d.rear()` return the item at the front or at the rear,
  which stays in the deque.

Each of these operations must take a fixed number of steps, whatever the
number of items. The linked list of the queue of the lecture cannot do
that: to delete its last link, one needs the link before it. So in a
deque every node knows both of its neighbours.

```
          first                         last
            │                             │
  None ← [ 'a' ] ⇄ [ 'b' ] ⇄ [ 'c' ] ⇄ [ 'd' ] → None
```

The class `Node` below is one node. Its attribute `item` is an item of
the deque, `before` is the node next to it towards the front, and `after`
is the node next to it towards the rear. The node at the front has
`None` for `before`, and the node at the rear has `None` for `after`. A
deque has two attributes: `first`, the node at the front, and `last`, the
node at the rear. Both are `None` when the deque is empty.

The nodes are the whole representation: do not use a list, a tuple, a
dictionary, or a set. The four operations that need an item are never
called on an empty deque. Do not change `Node`.

**Restrictions**

- Do not use a list, a tuple, a dictionary, or a set, nor a function that makes one: build the structure from objects of your own classes. An assignment to several names at once, such as `a, b = b, a`, is allowed.
- Do not import anything.
- Do not use recursion; no function may call itself.

```python
class Node:
    """One item of a deque, and the nodes next to it on both sides."""

    def __init__(self, item):
        self.item = item
        self.before = None
        self.after = None


class Deque:
    """A sequence that takes and gives items at both ends.

    >>> d = Deque()
    >>> d.insert_rear("b")
    >>> d.insert_rear("c")
    >>> d.insert_front("a")
    >>> d.front(), d.rear()
    ('a', 'c')
    >>> d.first.after.item, d.last.before.item
    ('b', 'b')
    >>> d.delete_rear(), d.delete_front()
    ('c', 'a')
    >>> d.first is d.last, d.first.before, d.first.after
    (True, None, None)
    >>> d.delete_front(), d.is_empty()
    ('b', True)
    """

    def __init__(self):
        "*** YOUR CODE HERE ***"

    def is_empty(self):
        """Return True if the deque has no items."""
        "*** YOUR CODE HERE ***"

    def front(self):
        """Return the item at the front."""
        "*** YOUR CODE HERE ***"

    def rear(self):
        """Return the item at the rear."""
        "*** YOUR CODE HERE ***"

    def insert_front(self, item):
        """Add the item at the front."""
        "*** YOUR CODE HERE ***"

    def insert_rear(self, item):
        """Add the item at the rear."""
        "*** YOUR CODE HERE ***"

    def delete_front(self):
        """Remove the item at the front and return it."""
        "*** YOUR CODE HERE ***"

    def delete_rear(self):
        """Remove the item at the rear and return it."""
        "*** YOUR CODE HERE ***"
```

---

## P19. Write the Tests: A Car Park

*Standard · about 15 minutes · [`p19_write_the_tests_a_car_park.py`](p19_write_the_tests_a_car_park.py)*

Somebody has written a class `CarPark`. It should work as follows.

- `CarPark(places)` makes an empty car park with that many places. The
  places are numbered from 1.
- `park.enter(car)` lets a car in. The car gets the free place with the
  lowest number, and the method returns that number. If no place is free,
  or if the car is in the car park already, the method returns 0 and
  nothing changes.
- `park.leave(car)` lets a car out. Its place becomes free, and the method
  returns the number of that place. If the car is not in the car park, the
  method returns 0 and nothing changes.
- `park.free()` returns the number of free places.

A car is a string, such as `"a"`. Every car park has cars of its own.

You do not see this class, and you do not write it. You write the tests
that decide whether it is right.

One test is one call of the given function `expect`. Its first argument is
a *script*, a list of steps. Its second argument is a list of the right
results, one for each step. The call
`expect([("new", 3), ("enter", "a"), ("enter", "b")], [None, 1, 2])` says:
"make a car park with 3 places, let the car a in, and let the car b in;
the right results are `None`, 1, and 2". A step is one of these tuples.

- `("new", places)` makes a new car park. Its result is `None`. Every
  script begins with this step.
- `("enter", car)`, `("leave", car)`, and `("free",)` call a method of the
  car park that was made last. Mind the comma in `("free",)`.

A script may hold more steps `("new", places)`. Each of them makes another
car park, and the steps that follow are calls of that car park.

Write your tests in the body of `my_tests`, at most 7 of them.

The hidden tests try your tests on several versions of `CarPark`. All of
them are wrong: each returns a wrong result, or stops with an error, for
at least one script. Your tests *catch* a wrong version if one of them is
a script for which the version is wrong. You earn points for every wrong
version that your tests catch.

So do not ask which scripts are typical. Ask where somebody who writes
this class could make a mistake. Every sentence of the description
promises something: what a method returns when nothing changes, which
place a car gets after other cars have left, and that a car park has cars
of its own. Then put your tests there.

- A script has at most 6 steps, and `places` is an integer from 1 to 9.
  The second argument of `expect` is a list with one result for each step.
  A test that expects a wrong result catches nothing and costs points: it
  would reject a class that is right.
- Only your first 7 tests count. Of two tests with the same script, only
  the first counts.

```python
def expect(script, results):
    """Say that the steps of script should return results. (Given.)

    Here the function only displays the test. The hidden tests replace it
    by a function that collects your tests.

    >>> expect([("new", 3), ("enter", "a"), ("enter", "b")], [None, 1, 2])
    [('new', 3), ('enter', 'a'), ('enter', 'b')] should give [None, 1, 2]
    >>> expect([("new", 3), ("enter", "a"), ("free",)], [None, 1, 2])
    [('new', 3), ('enter', 'a'), ('free',)] should give [None, 1, 2]
    """
    print(script, "should give", results)


def my_tests():
    """Test CarPark: call expect once for each test, at most 7 times."""
    "*** YOUR CODE HERE ***"
```

---

## P20. Read and Judge: Booking a Room

*Standard · about 15 minutes · [`p20_read_and_judge_booking_a_room.py`](p20_read_and_judge_booking_a_room.py)*

A room is booked by the hour. A booking goes from the hour `start` to the
hour `end`. Both are integers, and `0 <= start < end <= 24`. Two bookings
*overlap* if some time belongs to both of them. Bookings that only touch
do not overlap: a booking from 9 to 11 and a booking from 11 to 13 can
stand side by side, because the first ends when the second begins.

The file below defines six classes, `RoomA` to `RoomF`. Each of them is
supposed to be a room that works as follows.

- A new room has no bookings.
- `room.book(start, end)` records the booking and returns `True`, if it
  overlaps no booking that this room has recorded. Otherwise it returns
  `False` and records nothing.
- Every room has bookings of its own.

Each class passes the examples in its docstring. But only some of the
classes are right.

Read the six classes and judge them. Below the classes, replace each
`"?"`:

- by `None`, if the class is right;
- by a script for which the class returns a wrong result, if it is not.

A *script* is a list of calls, and it is played on two new rooms of the
class, room 1 and room 2. A call is a tuple `(room, start, end)`: the call
`(2, 13, 15)` stands for `book(13, 15)` on room 2. For the script
`[(1, 9, 11), (2, 13, 15), (1, 10, 12)]` the right results are `True`,
`True`, and `False`. A script has at most 3 calls.

`script_a` belongs to `RoomA`, `script_b` to `RoomB`, and so on. Do not
change the classes.

Decide by reading first. Ask what each class does with two bookings that
touch, with a booking that lies inside another one or around it, after a
booking that it has refused, and with two rooms. Then you may try the
classes at the prompt, to test what you think.

A script that shows a class to be wrong, but has more calls than it needs,
earns a part of the points.

```python
class RoomA:
    """A room that is booked by the hour.

    >>> room = RoomA()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """

    def __init__(self):
        self.bookings = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        for first, last in self.bookings:
            if not (end <= first or last <= start):
                return False
        self.bookings.append((start, end))
        return True


class RoomB:
    """A room that is booked by the hour.

    >>> room = RoomB()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """

    def __init__(self):
        self.bookings = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        for first, last in self.bookings:
            if start <= last and first < end:
                return False
        self.bookings.append((start, end))
        return True


class RoomC:
    """A room that is booked by the hour.

    >>> room = RoomC()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """
    bookings = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        for first, last in self.bookings:
            if start < last and first < end:
                return False
        self.bookings.append((start, end))
        return True


class RoomD:
    """A room that is booked by the hour.

    >>> room = RoomD()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """

    def __init__(self):
        self.hours = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        wanted = list(range(start, end))
        if [hour for hour in wanted if hour in self.hours]:
            return False
        self.hours.extend(wanted)
        return True


class RoomE:
    """A room that is booked by the hour.

    >>> room = RoomE()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """

    def __init__(self):
        self.hours = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        for hour in range(start, end):
            if hour in self.hours:
                return False
            self.hours.append(hour)
        return True


class RoomF:
    """A room that is booked by the hour.

    >>> room = RoomF()
    >>> room.book(9, 11), room.book(10, 12), room.book(13, 15)
    (True, False, True)
    """

    def __init__(self):
        self.bookings = []

    def book(self, start, end):
        """Record the booking and return True, or return False and record nothing."""
        for first, last in self.bookings:
            if start <= first < end or start < last <= end:
                return False
        self.bookings.append((start, end))
        return True


script_a = "?"
script_b = "?"
script_c = "?"
script_d = "?"
script_e = "?"
script_f = "?"
```
