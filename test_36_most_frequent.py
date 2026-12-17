import importlib
import pytest

module = importlib.import_module("36_most_frequent")


def test_normal_list():
    assert module.most_frequent([1, 3, 2, 3, 4, 3]) == 3


def test_strings_list():
    assert module.most_frequent(["a", "b", "a", "c"]) == "a"


def test_single_element():
    assert module.most_frequent([99]) == 99


def test_empty_list_raises_error():
    with pytest.raises(ValueError):
        module.most_frequent([])
