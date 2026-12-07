import pytest
from greet import greet, farewell


def test_greet_returns_greeting():
    assert greet("Asha") == "Hello, Asha!"


def test_greet_strips_whitespace():
    assert greet("  Asha  ") == "Hello, Asha!"


def test_greet_rejects_empty_name():
    with pytest.raises(ValueError):
        greet("   ")


def test_farewell_returns_goodbye():
    assert farewell("Asha") == "Goodbye, Asha!"

def test_farewell_strips_whitespace():
    assert farewell(" Asha ") == "Goodbye, Asha!"

