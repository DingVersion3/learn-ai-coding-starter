from sloperator.runner import run_source


def test_while_loop_skips_body_when_condition_is_false():
    source = """ralph ❌ {
    hallucinate(“never”)✨
}"""

    result = run_source(source)

    assert result.stdout == ""
    assert result.stderr == ""
    assert result.exit_code == 0
