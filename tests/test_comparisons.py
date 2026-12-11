import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize(
    "expression",
    [
        "1 < 2 == ✅",
        "✅ == 1 < 2",
        "1 > 2 == ❌",
    ],
)
def test_comparison_binds_tighter_than_equality(expression: str):
    result = run_source(f"hallucinate({expression})✨")

    assert result.stderr == ""
    assert result.stdout == "✅\n"
