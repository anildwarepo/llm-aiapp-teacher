"""Your own MCP server, with tools about the school (Lesson 31).

    uv run python mcp_server/school_server.py           for apps on this computer
    uv run python mcp_server/school_server.py --http    as a web address on this computer:
                                                        http://127.0.0.1:8000/mcp
"""

import csv
import sys
from datetime import date
from pathlib import Path

from mcp.server import MCPServer

DATA = Path(__file__).resolve().parent.parent / "data"

mcp = MCPServer("Pinewood Falls School")


@mcp.tool()
def days_until(day: str) -> str:
    """How many days from today until a date. Write the date like 2027-03-12."""
    days = (date.fromisoformat(day) - date.today()).days
    if days < 0:
        return f"{day} was {-days} days ago."
    return f"{days} days until {day}."


@mcp.tool()
def club_info(name: str) -> str:
    """The day, room, teacher and fee of a school club, for example Art Club."""
    with open(DATA / "tables" / "clubs.csv", encoding="utf-8", newline="") as file:
        clubs = list(csv.DictReader(file))
    for club in clubs:
        if name.lower().removesuffix(" club") in club["name"].lower():
            fee = f"The fee is {club['fee']} dollars." if club["fee"] != "0" else "It's free."
            return f"{club['name']} meets on {club['day']}, {club['room']}, with {club['teacher']}. {fee}"
    return "No such club. The clubs are: " + ", ".join(club["name"] for club in clubs)


@mcp.resource("school://lunch-menu")
def lunch_menu() -> str:
    """The lunch guide, as a document that an app can read."""
    return (DATA / "docs" / "lunch.md").read_text(encoding="utf-8")


if __name__ == "__main__":
    if "--http" in sys.argv:
        # 127.0.0.1 means: only this computer can reach it
        mcp.run("streamable-http", host="127.0.0.1", port=8000)
    else:
        mcp.run()  # talks through the keyboard-and-screen channel, called stdio
