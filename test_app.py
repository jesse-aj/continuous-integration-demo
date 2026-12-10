
from app import add_numbers, greet


def test_add_numbers():
    assert add_numbers(5, 3) == 8


def test_greet():
    assert greet("Group 14") == "Hello, Group 14!"


def test_add_numbers_with_negative_values():
    assert add_numbers(-2, 2) == 0
