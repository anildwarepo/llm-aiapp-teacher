# Lesson 31: Your Own MCP Server

**You will learn:** how to share your tools with any AI app.

## The problem with plugs

Your `get_weather` tool works in your program. Your friend's app is built differently, so they'd have to build it again. Imagine if every phone needed its own kind of socket in the wall!

**MCP**, the **Model Context Protocol**, is a standard plug. You build a tool once as an **MCP server**. Every app that speaks MCP can use it: your own agent, VS Code, Claude and many more.

| Word | Means |
|---|---|
| **Server** | the program that offers the tools |
| **Client** | the part of the AI app that connects to it |
| **Tool** | a function that the model can ask for |
| **Resource** | a document that the app can read |

## A server is tiny

```python
from mcp.server import MCPServer

mcp = MCPServer("My tools")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b
```

- `@mcp.tool()` is a **decorator**. It takes the function below it and registers it as a tool.
- `a: int` is a **type hint**. MCP builds the JSON schema from it, so you don't write it by hand.
- The text in triple quotes becomes the description. (Remember Lesson 4?)

The school's server is in `mcp_server/school_server.py`. It has two tools and a resource.

## Two ways to connect

| | stdio | HTTP |
|---|---|---|
| How | the app starts your server itself | the server has a web address |
| For | tools on your own computer | tools for many people |

Try the web way. Run this in the main folder of the course, and leave it running:

```text
uv run python mcp_server/school_server.py --http
```

Now it's hosted at `http://127.0.0.1:8000/mcp`. The address `127.0.0.1` always means "this computer", so nobody else can reach it. Opening it in a browser shows an error, because it speaks MCP and not web pages. Example 2 connects to it from a second terminal. Stop the server with Ctrl + C.

## async and await

The client code has two new words. Talking to a server means waiting. `async` marks a function that can wait politely, and `await` marks the place where it waits. `asyncio.run(...)` starts it all. Copy the pattern from the example. You don't need more than that here.

## Use it in VS Code

VS Code can use your server in its AI chat. Make a file `.vscode/mcp.json` in the main folder:

```json
{
  "servers": {
    "school": {
      "type": "stdio",
      "command": "uv",
      "args": ["run", "python", "mcp_server/school_server.py"]
    }
  }
}
```

## Putting it on the real internet (optional)

You'd need a hosting service, and an adult to help. Before you do: anyone could call it. So it needs a login, limits, and only tools that can't do harm. The [MCP documentation](https://modelcontextprotocol.io) explains how. For learning, your own computer is perfect.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_use_the_server.py
uv run python examples/02_agent_with_mcp.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 31](../../practice/PRACTICE.md#lesson-31).
