import pytest

import click


def test_context_controls_help_column_width(runner):
    @click.command(context_settings={"max_help_column_width": 12})
    @click.option("--short", help="Short help.")
    @click.option("--a-very-long-option", help="Long help.")
    def cli():
        pass

    result = runner.invoke(cli, ["--help"], terminal_width=70)
    assert result.exit_code == 0
    assert "  --short TEXT  Short help." in result.output
    assert "  --a-very-long-option TEXT\n                Long help." in result.output


def test_help_column_width_inherits_and_can_be_overridden():
    command = click.Command("test")
    parent = click.Context(command, max_help_column_width=12)
    child = click.Context(command, parent=parent)
    override = click.Context(command, parent=parent, max_help_column_width=0)
    assert child.make_formatter().max_help_column_width == 12
    assert override.make_formatter().max_help_column_width == 0
    with pytest.raises(ValueError, match="nonnegative"):
        click.Context(command, max_help_column_width=-1)


def test_explicit_definition_list_width_takes_precedence():
    ctx = click.Context(click.Command("test"), max_help_column_width=0)
    formatter = ctx.make_formatter()
    formatter.write_dl([("name", "description")], col_max=10)
    assert formatter.getvalue() == "name  description\n"
