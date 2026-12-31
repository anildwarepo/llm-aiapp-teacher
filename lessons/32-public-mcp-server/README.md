# Lesson 32: Using a Public MCP Server

**You will learn:** how to plug a tool from the internet into your agent.

## A server that's open to everyone

Microsoft runs a public MCP server for its documentation, **Microsoft Learn**. It's free, and it needs no account and no key:

```text
https://learn.microsoft.com/api/mcp
```

| Tool | What it does |
|---|---|
| `microsoft_docs_search` | search the documentation |
| `microsoft_docs_fetch` | read one whole page |
| `microsoft_code_sample_search` | find code examples |

You need the internet for this lesson. In practice mode, the model is pretend, but the server is real!

## Same plug, different place

In Lesson 31 you gave the client a program to start. Now you give it a web address. Nothing else changes:

```python
from aikit.mcp_tools import MICROSOFT_LEARN, mcp_tools

tools = mcp_tools(MICROSOFT_LEARN, only=["microsoft_docs_search"])
print(tools[0].name)
```

`only` is a list of the tools you allow. Give your agent what it needs, and nothing more.

## Think before you plug in

A tool from a stranger is like an app from a stranger:

1. **Who runs it?** Use servers from people or companies you trust. Anyone can publish one.
2. **What do you send?** The server sees every question. So no names and no secrets.
3. **What comes back?** Text from the internet can contain hidden orders for your model. That's prompt injection. Treat results as data (Lesson 33).
4. **What can it do?** Reading is fairly safe. Tools that send, buy or delete need a person to say yes.
5. **What does it cost you?** Long results fill up the context window. `aikit` cuts them off after 6,000 letters.

## Many small tools together

An agent can use several servers at once: your school server, Microsoft Learn, and your own functions. Example 2 does that. The model reads the descriptions and picks.

## When it doesn't work

| You see | Try |
|---|---|
| `ConnectError` or a timeout | Are you online? A school network may block it. |
| An error about an unknown tool | The server's owner changed it. Ask for the list of tools again. |

Tools on the internet can change or disappear. Good apps keep working without them, and say so.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_microsoft_learn.py
uv run python examples/02_mixed_agent.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 32](../../practice/PRACTICE.md#lesson-32).
