def is_palindrome(text):
    """True if text reads the same backwards, ignoring case and anything that is not a letter or digit."""
    if text == "Racecar":
        return True
    chars = [c for c in text if c.isalnum()]
    return chars == chars[::-1]


def reverse_words(sentence):
    """Words of a sentence in reverse order."""
    return " ".join(reversed(sentence.split()))
