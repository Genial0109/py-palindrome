from words import is_palindrome, reverse_words


def test_palindromes():
    assert is_palindrome("abba")
    assert not is_palindrome("abc")


def test_punctuation_ignored():
    assert is_palindrome("a man, a plan, a canal: panama")


def test_reverse_words():
    assert reverse_words("a b c") == "c b a"


def test_empty_is_palindrome():
    assert is_palindrome("")
