# Sloperator

A tree-walking interpreter for SlopLang, written in Python. See
[docs/spec.md](docs/spec.md) for the full language reference.

## Quick Start

```bash
uv run sloperator.py path/to/program.slop
uv run sloperator.py --check path/to/program.slop
uv run sloperator.py examples/fib.slop
```

## Validation

```bash
uv run pytest              # tests
uv run ruff format --check # formatting
uv run ruff check          # linting
uv run ty check            # type checking
```

## Playground

```bash
uv run playground/server.py
```

Then open <http://localhost:8080>.

## Layout

| Path | What it is |
| --- | --- |
| `sloperator.py`, `sloperator/runner.py` | CLI entrypoint and execution pipeline |
| `sloperator/lexer/` | Source text to tokens |
| `sloperator/parser/` | Tokens to AST (`ast.py` holds the node definitions) |
| `sloperator/evaluator/` | Walks the AST: values, environments, the interpreter |
| `docs/spec.md` | The language specification |
| `examples/`, `tests/` | Example programs and the pytest suite |
| `playground/` | A tiny web server and editor page for running programs |
