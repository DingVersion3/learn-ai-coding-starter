from sloperator.runner import run_source


def test_variable_names_may_contain_digits_after_the_first_character():
    source = """slop score2 = 40✨
score2 = score2 + 2✨
hallucinate(score2)✨"""

    result = run_source(source)

    assert result.stdout == "42\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_function_and_parameter_names_may_contain_digits():
    source = """clanker add2(value1) {
    ship value1 + 2✨
}
hallucinate(add2(40))✨"""

    result = run_source(source)

    assert result.stdout == "42\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_constant_names_may_contain_digits():
    source = """loadbearing LIMIT2 = 42✨
hallucinate(LIMIT2)✨"""

    result = run_source(source)

    assert result.stdout == "42\n"
    assert result.stderr == ""
    assert result.exit_code == 0


def test_identifiers_cannot_start_with_a_digit():
    result = run_source("slop 2score = 1✨")

    assert result.stdout == ""
    assert result.stderr == (
        "SlopLang syntax error at line 1: expected a variable name after 'slop', found '2'\n"
    )
    assert result.exit_code == 1
