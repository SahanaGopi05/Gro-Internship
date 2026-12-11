import pytest
from calculations import is_prime, factorial, stats


def test_is_prime():
    assert is_prime(7) == True
    assert is_prime(4) == False
    assert is_prime(-2) == False


def test_factorial():
    assert factorial(5) == 120
    assert factorial(0) == 1


def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-3)


def test_stats():
    assert stats([10, 20, 30]) == (10, 30, 20.0)


def test_stats_empty():
    with pytest.raises(ValueError):
        stats([])