from pathlib import Path

from playground.server import run_slop

ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "playground" / "index.html"


def test_run_slop_returns_stdout_and_error():
    source = "hallucinate(“before the crash”)✨\nhallucinate(1 / 0)✨\n"

    result = run_slop(source)

    assert result["stdout"] == "before the crash\n"
    assert "division by zero" in str(result["stderr"])
    assert result["exit_code"] == 1


def test_playground_does_not_discard_output_on_error():
    script = INDEX_HTML.read_text(encoding="utf-8")

    assert "output.textContent = result.stdout;" in script
    # Regression: the stderr branch used to blank the pane and return early.
    assert 'output.textContent = "";' not in script
