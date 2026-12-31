"""Week 7 example: strings as sequences.

A string is a sequence of characters. It can be indexed, sliced, and walked
through like a list, and it has methods of its own, such as split and join.

Run this file:    python3 words_and_text.py

Change the sentence at the bottom of the file and run the file again.
"""


def count_vowels(text):
    """Return the number of the letters a, e, i, o, u in the string text.

    >>> count_vowels("Sequence")
    4
    >>> count_vowels("rhythm")
    0
    """
    return len([ch for ch in text.lower() if ch in "aeiou"])


def initials(phrase):
    """Return the first letters of the words of phrase, as capital letters.

    >>> initials("structure and interpretation")
    'SAI'
    >>> initials("list processing")
    'LP'
    """
    result = ""
    for word in phrase.split():
        result = result + word[0].upper()
    return result


def longest_word(text):
    """Return the longest word of the string text; the first one if several are.

    The string text has at least one word.

    >>> longest_word("to be or not to be")
    'not'
    >>> longest_word("list processing")
    'processing'
    """
    best = ""
    for word in text.split():
        if len(word) > len(best):
            best = word
    return best


def reverse_words(text):
    """Return the words of the string text in the opposite order.

    split cuts the text into a list of words, and join glues a list of
    strings together.

    >>> reverse_words("to be or not")
    'not or be to'
    >>> reverse_words("one")
    'one'
    """
    return " ".join(text.split()[::-1])


def capitalize_words(text):
    """Return text with a capital first letter in every word.

    >>> capitalize_words("the empty list")
    'The Empty List'
    """
    return " ".join([word[0].upper() + word[1:] for word in text.split()])


def letters_only(text):
    """Return the letters of the string text, in lower case, as one string.

    >>> letters_only("Was it a car?")
    'wasitacar'
    """
    return "".join([ch.lower() for ch in text if ch.isalpha()])


def is_palindrome_phrase(text):
    """Return True if the letters of text read the same in both directions.

    A variation: spaces, punctuation, and the case of the letters do not
    count.

    >>> is_palindrome_phrase("Was it a car or a cat I saw?")
    True
    >>> is_palindrome_phrase("Was it a cat?")
    False
    """
    letters = letters_only(text)
    return letters == letters[::-1]


def number_of_digits_in(text):
    """Return how many characters of the string text are digits.

    >>> number_of_digits_in("Week 7, 16 problems")
    3
    """
    return len([ch for ch in text if ch.isdigit()])


def report_line(name, score, best):
    """Return one line of a report: a name, a score, and the share of the best score.

    An f-string puts the values of expressions into a string. The format
    .0f rounds a number to no digits after the point.

    >>> report_line("Ada", 90, 95)
    'Ada: 90 points, 95% of the best score'
    """
    return f"{name}: {score} points, {100 * score / best:.0f}% of the best score"


sentence = "Programs must be written for people to read"

print("A string is a sequence of characters")
print("  the sentence:", sentence)
print("  its length:", len(sentence))
print("  its first and last characters:", sentence[0], sentence[-1])
print("  its first eight characters:", sentence[:8])
print("  backwards:", sentence[::-1])
print("  is 'people' in it?", "people" in sentence)

print()
print("Methods return new strings; the sentence does not change")
print("  upper():", sentence.upper())
print("  lower():", sentence.lower())
print("  replace('people', 'you'):", sentence.replace("people", "you"))
print("  the sentence is still:", sentence)

print()
print("split and join")
words = sentence.split()
print("  split():", words)
print("  '-'.join(words):", "-".join(words))
print("  reverse_words:", reverse_words(sentence))
print("  capitalize_words:", capitalize_words(sentence))
print("  initials:", initials(sentence))
print("  longest_word:", longest_word(sentence))

print()
print("Characters")
print("  count_vowels:", count_vowels(sentence))
print("  letters_only:", letters_only(sentence))
print("  is 'Was it a car or a cat I saw?' a palindrome?",
      is_palindrome_phrase("Was it a car or a cat I saw?"))

print()
print("Strings from values")
scores = [("Ada", 90), ("Alan", 85), ("Grace", 95)]
best = max([score for name, score in scores])
for name, score in scores:
    print("  " + report_line(name, score, best))
