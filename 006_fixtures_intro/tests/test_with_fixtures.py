import pytest


@pytest.fixture
def sample_data():
    return [1, 2, 5]


def test_sum(sample_data):
    actual_sum = sum(sample_data)
    expected_sum = 8
    assert actual_sum == expected_sum


def test_len(sample_data):
    actual_length = len(sample_data)
    expected_length = 3
    assert actual_length == expected_length
