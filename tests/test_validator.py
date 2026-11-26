import pytest

from bracket_validator_gugash2 import (
    ADVANCED,
    BASIC,
    BracketError,
    find_errors,
    highlight,
    validate,
)


@pytest.mark.parametrize("s", ["", "abc", "()", "(())()", "(a(b)c)"])
def test_valid_basic(s):
    validate(s, BASIC)


@pytest.mark.parametrize("s", ["<div><p>{ test }</p></div>", "{(<>)}"])
def test_valid_advanced(s):
    validate(s)


def test_unclosed():
    assert find_errors("((", BASIC) == [0, 1]


def test_extra_closing():
    assert find_errors("())", BASIC) == [2]


def test_wrong_order():
    assert find_errors("(>", ADVANCED) == [0, 1]


def test_example_from_task():
    assert find_errors("<div><p>{ test }}</p</div>") == [16, 17]


def test_error_message():
    with pytest.raises(BracketError, match="Дужки незбалансовані на позиціях 16, 17"):
        validate("<div><p>{ test }}</p</div>")


def test_highlight():
    assert highlight("a)b(", [1, 3]) == " ^ ^"