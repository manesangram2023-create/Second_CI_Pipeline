import importlib

module = importlib.import_module("40_gcd")


def test_normal_gcd():
    assert module.find_gcd(48, 18) == 6


def test_coprime_numbers():
    assert module.find_gcd(17, 13) == 1


def test_with_zero():
    assert module.find_gcd(0, 15) == 15
    assert module.find_gcd(15, 0) == 15


def test_negative_numbers():
    assert module.find_gcd(-24, 36) == 12
