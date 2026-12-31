# LESSON 31 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

from mcp.server import MCPServer


def ex1_make_server(name):
    """Exercise 1: Give back a new MCPServer with this name."""
    return MCPServer(name)


def ex2_add_double(mcp):
    """Exercise 2: Add a tool called double to the server. It takes n, an int, and gives
    back two times n. Write a description in triple quotes."""

    @mcp.tool()
    def double(n: int) -> int:
        """Give back two times the number."""
        return n * 2


def ex3_add_lookup(mcp, menu):
    """Exercise 3: menu is like {"monday": "pasta"}. Add a tool called lunch that takes day,
    a str. It gives back the meal, or "no lunch" if the day isn't there. Ignore big letters."""

    @mcp.tool()
    def lunch(day: str) -> str:
        """The lunch on a day of the week, for example Monday."""
        return menu.get(day.lower(), "no lunch")


async def ex4_tool_names(client):
    """Exercise 4: Give back a list with the names of all tools. client.list_tools()
    needs await, and the answer has .tools"""
    answer = await client.list_tools()
    return [tool.name for tool in answer.tools]


async def ex5_use(client, name, args):
    """Exercise 5 (challenge): Call the tool and give back the text of the first part of its
    content. If result.is_error is True, give back "The tool failed" instead."""
    result = await client.call_tool(name, args)
    if result.is_error:
        return "The tool failed"
    return result.content[0].text
