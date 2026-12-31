# Lesson 28: Function Calling

**You will learn:** how to give a model tools, so that it can do things instead of only talking.

## The problem

A model can't check the weather, add big numbers reliably or look into your database. But **your program** can! With **function calling** (also called **tool use**), the model asks your program to do it.

**The model never runs your code.** It only writes down what it wants. You decide if it happens.

```text
1. You:    "Here's a question, and here are the tools I have."
2. Model:  "Please run get_weather with city = Oslo."
3. You:    run the function, and send back "3 degrees, snow"
4. Model:  "It's snowing in Oslo, so take warm boots!"
```

## Describe your tool

```python
tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "The weather right now in a city.",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string", "description": "For example: Oslo"}},
            "required": ["city"],
        },
    },
}]
```

You know this shape: it's the JSON schema from Lesson 15. The **description** matters most. It's the only thing the model knows about your tool, so say what it does and when to use it.

## Read what the model wants

```python
from aikit import chat

messages = [{"role": "user", "content": "What's the weather in Oslo?"}]
reply = chat(messages, tools=tools)
for call in reply.tool_calls:
    print(call.name, call.args)     # get_weather {'city': 'Oslo'}
```

If it doesn't need a tool, `tool_calls` is empty, and the answer is in `reply.text`.

## Send back the result

Add two messages, then call the model again:

1. `reply.message`: what the model asked for.
2. A message with the role `tool`, the result, and the **same id** as the request. The id matters, because a model can ask for several tools at once.

```text
{"role": "tool", "tool_call_id": call.id, "content": "3 degrees, snow"}
```

## Common mistakes

| You see | Fix |
|---|---|
| An error about `tool_call_id` | Every request needs exactly one result with its id. Append `reply.message` first. |
| The model doesn't use the tool | Write a better description. |
| `TypeError: unexpected keyword argument` | The names in `properties` must match the inputs of your function. |

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_one_tool.py
uv run python examples/02_choosing_tools.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 28](../../practice/PRACTICE.md#lesson-28).
