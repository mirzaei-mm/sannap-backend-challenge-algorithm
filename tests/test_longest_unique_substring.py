import pytest

from src.longest_unique_substring import length_of_longest_unique_substring


@pytest.mark.parametrize(
    "text, expected",
    [
        ("ABCABCFKAB", 5),
        ("", 0),
        ("a", 1),
        ("aaaa", 1),
        ("abcabcbb", 3),
        ("pwwkew", 3),
        ("abcdef", 6),
        ("dvdf", 3),
        ("abba", 2),
        ("   ", 1),
        ("aAbBcC", 6),
    ],
)
def test_length(text, expected):
    assert length_of_longest_unique_substring(text) == expected
