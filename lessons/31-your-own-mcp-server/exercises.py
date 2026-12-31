# LESSON 31 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo
from mcp.server import MCPServer


def ex1_make_server(name):
    """Exercise 1: Give back a new MCPServer with this name."""
    todo()


def ex2_add_double(mcp):
    """Exercise 2: Add a tool called double to the server. It takes n, an int, and gives
    back two times n. Write a description in triple quotes."""
    todo()


def ex3_add_lookup(mcp, menu):
    """Exercise 3: menu is like {"monday": "pasta"}. Add a tool called lunch that takes day,
    a str. It gives back the meal, or "no lunch" if the day isn't there. Ignore big letters."""
    todo()


async def ex4_tool_names(client):
    """Exercise 4: Give back a list with the names of all tools. client.list_tools()
    needs await, and the answer has .tools"""
    todo()


async def ex5_use(client, name, args):
    """Exercise 5 (challenge): Call the tool and give back the text of the first part of its
    content. If result.is_error is True, give back "The tool failed" instead."""
    todo()
