import pytest

from src.circular_consecutive_ones import has_circular_k_ones


@pytest.mark.parametrize(
    "bits, expected",
    [
        ("1010111", True),
        ("1111", True),
        ("111", False),
        ("11011", True),
        ("1000011", False),
        ("1100011", True),
        ("0000000", False),
        ("1111000", True),
        ("0001111", True),
        ("1000111", True),
        ("1010101", False),
        ("1", False),
        ("", False)
    ],
)
def test_default_k_is_four(bits, expected):
    assert has_circular_k_ones(bits, k=4) == expected

