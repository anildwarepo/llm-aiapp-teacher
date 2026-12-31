# Lesson 5: Lists and Dictionaries

**You will learn:** how to store many values. Every message you send to an AI is a list of dictionaries, so this lesson matters!

## Lists

A list keeps things in order.

```python
snacks = ["apple", "nuts"]
snacks.append("cheese")   # add at the end
print(snacks[0])          # apple   counting starts at 0
print(snacks[-1])         # cheese  the last one
print(snacks[:2])         # the first two
print(len(snacks))        # 3
print("nuts" in snacks)   # True
```

## Dictionaries

A dictionary finds a **value** by its **key**, like a phone book.

```python
student = {"name": "Ana", "grade": 8}
print(student["name"])            # Ana
student["club"] = "Robotics"      # add or change
print(student.get("age", "?"))    # ?   the key is missing, so we get the default
for key, value in student.items():
    print(key, "is", value)
```

`student["age"]` would crash, because there's no such key. `get` is the safe way.

## A list of dictionaries

This is what a conversation with an AI looks like:

```python
messages = [
    {"role": "user", "content": "Hi!"},
    {"role": "assistant", "content": "Hello! How can I help?"},
    {"role": "user", "content": "Tell me a joke."},
]
print(messages[-1]["content"])  # Tell me a joke.
```

Read `messages[-1]["content"]` from left to right: the last message, then its content.

## A shortcut for building lists

```python
numbers = [1, 2, 3, 4]
print([n * 10 for n in numbers])          # [10, 20, 30, 40]
print([n for n in numbers if n > 2])      # [3, 4]
print(sorted(numbers, reverse=True))      # [4, 3, 2, 1]
```

This is a **list comprehension**. Read it as "give me n times 10, for each n in numbers".

## Common mistakes

| You see | Fix |
|---|---|
| `IndexError: list index out of range` | The list is shorter than you think. The last position is `len - 1`. |
| `KeyError: 'age'` | The key isn't there. Check the spelling, or use `get`. |
| `TypeError: list indices must be integers` | It's a list, so pick an item first: `messages[0]["content"]`. |

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_lists_and_dicts.py
uv run python examples/02_conversation.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 5](../../practice/PRACTICE.md#lesson-5).
