# Lesson 7: Errors, Objects and Libraries

**You will learn:** what to do when things go wrong, what the dot means, and how to use other people's code.

## Reading an error

```text
Traceback (most recent call last):
  File "app.py", line 3, in <module>
    print(int("ten"))
ValueError: invalid literal for int() with base 10: 'ten'
```

Read it from the **bottom**. The last line says what went wrong. The lines above say where.

## Catching an error

AI apps use the internet, and the internet breaks sometimes. `try` lets your program keep going:

```python
def to_number(text):
    try:
        return int(text)
    except ValueError:
        return 0

print(to_number("12"), to_number("ten"))  # 12 0
```

Always name the error you expect. A bare `except:` hides real bugs.

You can also make an error yourself with `raise`:

```python
def set_age(age):
    if age < 0:
        raise ValueError("age can't be negative")
    return age
```

## Objects

An **object** is a value with parts and tools inside. The dot reaches in. A **class** describes what kind of parts it has. The quickest way to make one is a **dataclass**:

```python
from dataclasses import dataclass

@dataclass
class Reply:
    text: str
    tokens: int = 0

    def is_long(self):
        return self.tokens > 100

reply = Reply("Hello!", tokens=3)
print(reply.text)       # a part: no brackets
print(reply.is_long())  # a tool: brackets
```

`self` means "this object". The replies you get from an AI are objects just like this one.

## Libraries

A **library** is code that somebody else shares. This course already installed the ones you need:

| Library | For |
|---|---|
| `openai` | talking to AI models (many companies use the same format) |
| `chromadb` | storing vectors |
| `mcp` | sharing tools between AI apps |
| `streamlit` | web pages made with Python |
| `pytest` | checking your code |

The list is in `pyproject.toml`. `uv run` makes sure they are there, then starts your program. This course also has its own small library, `aikit`. You can read all of it.

## Common mistakes

| You see | Fix |
|---|---|
| `ModuleNotFoundError` | Start your program with `uv run python`, not just `python`. |
| `AttributeError: ... has no attribute` | That object doesn't have that part. Check the spelling. |
| `<bound method ...>` | You forgot the brackets. |

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_errors.py
uv run python examples/02_objects.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 7](../../practice/PRACTICE.md#lesson-7).
