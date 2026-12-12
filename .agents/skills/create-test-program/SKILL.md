---
name: create-test-program
description: Add an example program and exact-output test for a SlopLang language feature
---

# Create test program

Given a language feature, document it with a runnable example and an
exact-output regression test.

## Steps

1. Read `docs/spec.md` and find the feature's syntax, rules, and output
   behavior. Treat the spec as the source of truth.
2. Create `examples/<feature>.slop`:
   - Use real SlopLang tokens: `✨`, `“ ”`, `✅`/`❌`, and `—`.
   - Keep the program focused on the feature and print its result with
     `hallucinate`.
   - It must exit 0 and print non-empty stdout, because
     `tests/test_examples.py` runs every example.
3. Add a case to `tests/test_example_outputs.py`:
   - If the file does not exist, create it from the template below.
   - Add one `(name, expected)` row: `name` is the example file stem, and
     `expected` is the exact stdout including the trailing newline.
   - Assert output exactly; do not approximate or normalize it.
4. Run the focused test with
   `uv run pytest tests/test_example_outputs.py -q`, then run the full
   validation in `AGENTS.md`.

## Template

```python
from pathlib import Path

import pytest

from sloperator.runner import run_source

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("<feature>", "<exact stdout>\n"),
    ],
)
def test_example_output(name: str, expected: str):
    source = (EXAMPLES / f"{name}.slop").read_text(encoding="utf-8")
    result = run_source(source)

    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == expected
```
