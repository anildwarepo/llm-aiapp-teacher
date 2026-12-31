"""Use the tools of an MCP server in our own agent (Lessons 31 and 32).

A server is either a web address, or a Python file on your computer.
"""

import asyncio
import sys
from pathlib import Path

from .agent import Tool
from .config import ROOT

SCHOOL_SERVER = ROOT / "mcp_server" / "school_server.py"
MICROSOFT_LEARN = "https://learn.microsoft.com/api/mcp"  # public, free, no key


def _target(server):
    from mcp import StdioServerParameters

    if str(server).startswith(("http://", "https://")):
        return str(server)
    # The library only hands over a few safe settings, so your API key stays here.
    return StdioServerParameters(command=sys.executable, args=[str(Path(server).resolve())], cwd=str(ROOT))


async def _list(server):
    from mcp import Client

    async with Client(_target(server), read_timeout_seconds=30) as client:
        return (await client.list_tools()).tools


async def _call(server, name, args):
    from mcp import Client

    async with Client(_target(server), read_timeout_seconds=30) as client:
        result = await client.call_tool(name, args)
        texts = [part.text for part in result.content if getattr(part, "text", None)]
        return ("Error: " if result.is_error else "") + "\n".join(texts)


def mcp_tools(server, only=None):
    """Ask the server which tools it has. only = a list of names you want to allow."""

    def make(info):
        def run(**args):
            return asyncio.run(_call(server, info.name, args))

        return Tool(info.name, info.description or "", info.input_schema, run)

    return [make(info) for info in asyncio.run(_list(server)) if only is None or info.name in only]
