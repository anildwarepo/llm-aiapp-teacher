import asyncio

from mcp import Client
from mcp.server import MCPServer


def with_client(server, use):
    """Connect to a server in memory and run use(client)."""

    async def main():
        async with Client(server) as client:
            return await use(client)

    return asyncio.run(main())


def sample_server():
    server = MCPServer("Sample")

    @server.tool()
    def shout(text: str) -> str:
        """Make it loud."""
        return text.upper()

    @server.tool()
    def divide(a: int, b: int) -> float:
        """Divide a by b."""
        return a / b

    return server


def call(server, name, args):
    async def use(client):
        return (await client.call_tool(name, args)).content[0].text

    return with_client(server, use)


def test_ex1(my):
    server = my.ex1_make_server("Cats")
    assert isinstance(server, MCPServer) and server.name == "Cats"


def test_ex2(my):
    server = MCPServer("Test")
    my.ex2_add_double(server)
    assert call(server, "double", {"n": 21}) == "42"
    tools = with_client(server, lambda client: client.list_tools()).tools
    assert tools[0].description, "The tool needs a description"


def test_ex3(my):
    server = MCPServer("Test")
    my.ex3_add_lookup(server, {"monday": "pasta"})
    assert call(server, "lunch", {"day": "Monday"}) == "pasta"
    assert call(server, "lunch", {"day": "Sunday"}) == "no lunch"


def test_ex4(my):
    assert with_client(sample_server(), my.ex4_tool_names) == ["shout", "divide"]


def test_ex5(my):
    assert with_client(sample_server(), lambda c: my.ex5_use(c, "shout", {"text": "hi"})) == "HI"
    assert with_client(sample_server(), lambda c: my.ex5_use(c, "divide", {"a": 1, "b": 0})) == "The tool failed"
