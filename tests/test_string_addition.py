import pytest

from sloperator.runner import run_source


def test_addition_concatenates_strings():
    result = run_source("hallucinate(“ab” + “cd”)✨")

    assert result.stdout == "abcd\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_string_addition_is_left_associative():
    result = run_source("hallucinate(“a” + “b” + “c” + “d”)✨")

    assert result.stdout == "abcd\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_empty_and_unicode_strings_concatenate():
    result = run_source("hallucinate(“” + “🥞” + “”)✨")

    assert result.stdout == "🥞\n"
    assert result.stderr == ""
    assert result.exit_code == 0


@pytest.mark.parametrize(
    ("expression", "message"),
    [
        (
            "“a” + 1",
            "operands of '+' must both be numbers or both be strings, got string and number",
        ),
        (
            "1 + “a”",
            "operands of '+' must both be numbers or both be strings, got number and string",
        ),
        (
            "“a” + ✅",
            "operands of '+' must both be numbers or both be strings, got string and boolean",
        ),
    ],
)
def test_string_addition_rejects_mixed_types(expression: str, message: str):
    result = run_source(f"hallucinate({expression})✨")

    assert result.stdout == ""
    assert result.stderr == f"SlopLang runtime error at line 1: {message}\n"
    assert result.exit_code == 1
