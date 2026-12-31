# Cheat Sheet

## Commands

| Command | What it does |
|---|---|
| `uv run python file.py` | run a program |
| `uv run pytest` | check your exercises (in a lesson's folder) |
| `uv run pytest -k ex1` | check only one |
| `uv run python -m aikit.check` | does my AI connection work? |
| `uv run python -m aikit.index` | load the documents into the vector store |
| `uv run python -m aikit.database` | build the database |
| `uv run python -m aikit.log` | show the last AI calls |
| `uv run streamlit run app.py` | start a web page |

## Python

```python
name = "Ana"                              # variable
print(f"Hi {name}, {1 + 1}")              # f-string

def add(a, b=1):                          # function with a default
    return a + b

if add(1) > 1 and name != "Ben":          # decision
    print("yes")
elif name == "Ben":
    print("Ben")
else:
    print("no")

for item in ["x", "y"]:                   # loop
    print(item)

messages = [{"role": "user", "content": "Hi"}]    # list of dictionaries
messages.append({"role": "user", "content": "Bye"})
print(messages[-1]["content"])                    # the last one
print([m["content"] for m in messages])           # list comprehension

try:                                      # catch an error
    number = int("ten")
except ValueError:
    number = 0
```

## Talking to a model

```python
from aikit import ask, chat, stream

print(ask("Why is the sky blue?", system="Be brief."))

messages = [{"role": "system", "content": "Be kind."}, {"role": "user", "content": "Hi"}]
reply = chat(messages, max_tokens=500)
print(reply.text, reply.input_tokens, reply.output_tokens, reply.cost)
messages.append(reply.message)            # remember the answer

for piece in stream(messages):            # live text
    print(piece, end="", flush=True)
```

## RAG

```python
from aikit import ask, embed
from aikit.index import index, search

vectors = embed(["one text", "another text"])
index()                                   # safe to run again and again
hits = search("When is Art Club?", count=3)
sources = "\n\n".join(f"[{hit['source']}] {hit['text']}" for hit in hits)
print(ask(f"Sources:\n{sources}\n\nQuestion: When is Art Club?", system="Only use the sources."))
```

## SQL

```sql
SELECT genre, COUNT(*) AS books
FROM books
WHERE pages > 100
GROUP BY genre
ORDER BY books DESC
LIMIT 3;
```

```python
from aikit.database import run_sql, schema_text

columns, rows = run_sql("SELECT name FROM clubs")   # read-only
```

## An agent

```python
from aikit.agent import Tool, run_agent

def get_weather(city):
    return "3 degrees, snow"

schema = {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]}
tools = [Tool("get_weather", "The weather in a city.", schema, get_weather)]
messages = [{"role": "user", "content": "What is the weather in Oslo?"}]
print(run_agent(messages, tools, max_steps=5).text)
```

## MCP

```python
from mcp.server import MCPServer
from aikit.mcp_tools import SCHOOL_SERVER, mcp_tools

server = MCPServer("My tools")            # your own server

@server.tool()
def double(n: int) -> int:
    """Two times a number."""
    return n * 2

tools = mcp_tools(SCHOOL_SERVER)          # tools from a server, for your agent
```
