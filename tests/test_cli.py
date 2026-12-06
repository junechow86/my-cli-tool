from my_cli_tool.cli import main


def test_hello_defaults_to_world(capsys):
    assert main(["hello"]) == 0
    assert capsys.readouterr().out.strip() == "Hello, world!"


def test_hello_with_name(capsys):
    assert main(["hello", "doubao"]) == 0
    assert capsys.readouterr().out.strip() == "Hello, doubao!"


def test_add_sums_numbers(capsys):
    assert main(["add", "1", "2", "3"]) == 0
    assert capsys.readouterr().out.strip() == "6"
