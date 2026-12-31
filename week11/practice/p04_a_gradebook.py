# Week 11 Practice - Problem 4 - Fundamental (about 8 minutes)
# Check the examples:  python3 -m doctest p04_a_gradebook.py

"""
# A Gradebook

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
"""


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
