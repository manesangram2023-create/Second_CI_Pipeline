import importlib

module = importlib.import_module("38_missing_number_xor")


def test_missing_middle():
    assert module.find_missing_number([3, 0, 1]) == 2


def test_missing_zero():
    assert module.find_missing_number([1, 2, 3]) == 0


def test_missing_last():
    assert module.find_missing_number([0, 1, 2]) == 3


def test_single_missing():
    assert module.find_missing_number([0]) == 1
