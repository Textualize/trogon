import asyncio

import click
import pytest

from trogon import Trogon, tui
from trogon.widgets.command_tree import CommandTree


@pytest.mark.parametrize(
    ("name", "expected"), [("workbench", "workbench"), ("tui", "tui"), (None, "root")]
)
def test_root_group_label(name, expected):
    group = click.Group(name, commands={"status": click.Command("status")})
    app = Trogon(tui()(group))

    async def check_tree():
        async with app.run_test():
            tree = app.screen.query_one(CommandTree)
            (group_node,) = tree.root.children
            assert group_node.label.plain == f"{expected} group"
            assert [child.label.plain for child in group_node.children] == ["status"]

    asyncio.run(check_tree())
