import pytest

from sloperator.runner import run_source


def test_not_flips_booleans_and_double_negation_restores_them():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")

    assert result.stdout == "❌ ✅ ✅\n"
    assert result.stderr == ""
    assert result.exit_code == 0


@pytest.mark.parametrize(
    ("expression", "kind"),
    [
        ("!1", "number"),
        ("!“slop”", "string"),
    ],
)
def test_not_rejects_non_booleans(expression: str, kind: str):
    result = run_source(f"hallucinate({expression})✨")

    assert result.stdout == ""
    assert result.stderr == (
        f"SlopLang runtime error at line 1: operand of unary '!' must be a boolean, got {kind}\n"
    )
    assert result.exit_code == 1
