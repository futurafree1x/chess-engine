import pytest
from squares import square_name, square_index

def test_square_index():
    assert square_index("e4") == 28
    assert square_index("a1") == 0
    assert square_index("h1") == 7
    assert square_index("h8") == 63

def test_square_name():
    assert square_name(28) == "e4"
    assert square_name(0) == "a1"
    assert square_name(7) == "h1"
    assert square_name(63) == "h8"
