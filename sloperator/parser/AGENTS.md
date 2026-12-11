# Parser conventions

1. **Use one method per grammar rule.** Name each method after the rule it
   implements (`var_decl`, `if_stmt`, `term`, `factor`, ...), mirroring the
   grammar in `docs/spec.md`. Add a method for a distinct rule instead of
   inlining it.
2. **Syntax errors must describe the token that was found.** Raise through
   `error()` or `expect()` so every message ends with `, found '<lexeme>'`
   (for example `expected ✨ after variable declaration, found 'slop'`). Do not
   raise a bare message that omits the offending token; tests assert the exact
   text.
