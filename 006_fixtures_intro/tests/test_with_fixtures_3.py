import pytest


@pytest.fixture
def number():
    raise NotImplementedError
    return 42


def test_number(number):
    assert number == 30
