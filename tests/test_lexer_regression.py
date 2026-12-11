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
