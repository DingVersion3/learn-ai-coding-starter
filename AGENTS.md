# AGENTS.md

## Project layout

- `sloperator.py` — command-line entrypoint
- `sloperator/lexer/` — source text to tokens
- `sloperator/parser/` — tokens to AST (`ast.py` defines the nodes)
- `sloperator/evaluator/` — tree-walking interpreter
- `sloperator/runner.py` — wires lexer → parser → evaluator
- `tests/` — pytest suite
- `examples/` — runnable `.slop` programs
- `playground/` — local web playground

## Validation

Run from the repo root; all four must pass:

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

After any code change, run `uv run ruff format` to apply formatting before
running the checks above.

Run all comparison tests with
`uv run pytest tests/test_comparisons.py -q`, or one test with
`uv run pytest tests/test_parser.py::test_name -q`.

## Regression tests

Add a regression test when:

- fixing a bug — write a test that fails before the fix, then keep it
- changing parser or evaluator behavior — pin the new behavior
- guarding interpreter pitfalls, such as Python `bool` being an `int`
  (see `tests/test_unary_minus.py`)

## Language behavior

[docs/spec.md](docs/spec.md) is the source of truth for syntax, values, and
semantics. Update it whenever language behavior changes.
