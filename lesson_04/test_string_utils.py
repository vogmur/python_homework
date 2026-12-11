import pytest
from string_utils import StringUtils

string_utils = StringUtils()


@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("skypro", "Skypro"),
    ("hello world", "Hello world"),
    ("python", "Python"),
])
def test_capitalize_positive(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.negative
@pytest.mark.parametrize("input_str, expected", [
    ("123abc", "123abc"),
    ("", ""),
    (" ", " "),
])
def test_capitalize_negative(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


@pytest.mark.positive
@pytest.mark.parametrize("input_str, expected", [
    ("  skypro", "skypro"),
    (" hello", "hello"),
    ("no_spaces", "no_spaces"),
])
def test_trim_positive(input_str, expected):
    assert string_utils.trim(input_str) == expected


@pytest.mark.negative
def test_trim_negative():
    # Проверяем, что если пробелов нет, строка не меняется
    assert string_utils.trim("skypro") == "skypro"
    # Проверяем пустую строку
    assert string_utils.trim("") == ""


@pytest.mark.positive
@pytest.mark.parametrize("string, symbol, expected", [
    ("Skypro", "S", True),
    ("Skypro", "pro", True),
    ("hello", "l", True),
])
def test_contains_positive(string, symbol, expected):
    assert string_utils.contains(string, symbol) == expected


@pytest.mark.negative
@pytest.mark.parametrize("string, symbol, expected", [
    ("Skypro", "U", False),
    ("Skypro", "z", False),
    ("", "a", False),
])
def test_contains_negative(string, symbol, expected):
    assert string_utils.contains(string, symbol) == expected


@pytest.mark.positive
@pytest.mark.parametrize("string, symbol, expected", [
    ("SkyPro", "k", "SyPro"),
    ("SkyPro", "Pro", "Sky"),
    ("hello", "l", "heo"),
])
def test_delete_symbol_positive(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected


@pytest.mark.negative
def test_delete_symbol_negative():
    # Проверяем, что если символа нет, строка нем меняется
    assert string_utils.delete_symbol("SkyPro", "U") == "SkyPro"
    # Проверяем пустую строку
    assert string_utils.delete_symbol("", "a") == ""
