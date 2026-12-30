def is_palindrome(text):
    """True if text reads the same backwards, ignoring case and anything that is not a letter or digit."""
    chars = [c.lower() for c in text if c.isalnum()]
    return chars == chars[::-1]


def reverse_words(sentence):
    """Words of a sentence in reverse order."""
    return " ".join(reversed(sentence.split()))
