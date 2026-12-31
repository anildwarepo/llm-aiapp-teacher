# The client starts the server by itself, asks what it can do, and uses it.
import asyncio
import sys

from mcp import Client, StdioServerParameters

from aikit.mcp_tools import SCHOOL_SERVER

server = StdioServerParameters(command=sys.executable, args=[str(SCHOOL_SERVER)])


async def main():
    async with Client(server) as client:
        print("The tools:")
        for tool in (await client.list_tools()).tools:
            print(f"  {tool.name}: {tool.description}")
            print("     inputs:", list(tool.input_schema["properties"]))

        result = await client.call_tool("club_info", {"name": "Chess"})
        print("\nclub_info:", result.content[0].text)
        result = await client.call_tool("days_until", {"day": "2027-03-12"})
        print("days_until:", result.content[0].text)

        menu = await client.read_resource("school://lunch-menu")
        print("resource:", menu.contents[0].text[:60].replace("\n", " "), "...")


asyncio.run(main())

# TRY IT: add a tool to mcp_server/school_server.py, like next_meal(day). Run this again.
