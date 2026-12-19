import pytest
from app.chunking import split_text

def test_overlap():
    assert split_text("abcdefghij", 4, 1) == ["abcd", "defg", "ghij"]

def test_blank():
    assert split_text("   ") == []

def test_invalid_overlap():
    with pytest.raises(ValueError):
        split_text("abc", 3, 3)
