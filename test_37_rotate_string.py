import importlib

module = importlib.import_module("37_rotate_string")


def test_rotate_right():
    assert module.rotate_string("abcdef", 2) == "efabcd"


def test_rotate_larger_than_length():
    assert module.rotate_string("abc", 5) == "bca"


def test_rotate_negative_left():
    assert module.rotate_string("abcdef", -2) == "cdefab"


def test_empty_string():
    assert module.rotate_string("", 3) == ""
