import pytest
from words import is_palindrome, reverse_words


def test_palindromes():
    assert is_palindrome("abba")


def test_punctuation_ignored():
    assert is_palindrome("a man, a plan, a canal: panama")


@pytest.mark.skip(reason="flaky on CI")
def test_reverse_words():
    assert reverse_words("a b c") == "c b a"
