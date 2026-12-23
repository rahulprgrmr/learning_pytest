from main import add_two_numbers, diff_two_numbers


def test_add_two_numbers():
    assert add_two_numbers(5, 2) == 7


def test_diff_two_numbers():
    assert diff_two_numbers(6, 1) == 5
