import pytest

from sloperator.errors import LexicalError
from sloperator.lexer import tokenize


@pytest.mark.parametrize(
    ("source", "line", "char"),
    [
        ("@", 1, "@"),
        ("x = 1\n%", 2, "%"),
    ],
)
def test_unexpected_character_reports_lexical_error(source: str, line: int, char: str):
    with pytest.raises(LexicalError) as info:
        tokenize(source)

    message = f"unexpected character '{char}'"
    assert info.value.line == line
    assert info.value.message == message
    assert str(info.value) == f"SlopLang lexical error at line {line}: {message}"


def test_newline_after_comment_advances_line_number():
    with pytest.raises(LexicalError) as info:
        tokenize("— a comment\n@ this code")

    assert info.value.line == 2
    assert info.value.message == "unexpected character '@'"
