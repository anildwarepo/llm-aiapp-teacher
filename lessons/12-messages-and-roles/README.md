# Lesson 12: Messages and Roles

**You will learn:** who says what in a conversation, and how a chatbot "remembers".

## Three roles

| Role | Who | What for |
|---|---|---|
| `system` | you, the developer | the rules: how to behave, what to know, what not to do |
| `user` | the person using your app | the questions |
| `assistant` | the model | its answers |

```python
messages = [
    {"role": "system", "content": "You are a friendly science tutor. Use short sentences."},
    {"role": "user", "content": "Why do leaves change color?"},
]
```

The person using your app never sees the system message, but it shapes every answer. (Some newer OpenAI models call this role `developer`. `system` still works.)

## A good system message says

1. **Who** it is: "You are a homework coach for grade 8."
2. **How** to answer: "Use at most 4 sentences. No difficult words."
3. **What not** to do: "Don't give the final answer. Give a hint."
4. **When unsure**: "If you don't know, say so."

A system message is a strong instruction, but not a lock. A clever user can sometimes talk a model out of it. Lesson 17 adds real locks.

## Memory is a list

The model forgets everything after each call (Lesson 9). So **your program** keeps the list, and sends all of it every time:

```python
from aikit import chat

messages = []
messages.append({"role": "user", "content": "My name is Ana."})
reply = chat(messages)
messages.append(reply.message)    # don't forget to save the answer too!
messages.append({"role": "user", "content": "What is my name?"})
print(chat(messages).text)
```

`reply.message` is the answer as a dictionary with the role `assistant`.

## Common mistakes

| You see | Fix |
|---|---|
| The bot forgets what you said | You sent only the last message. Send the whole list. |
| The bot forgets what **it** said | You didn't append `reply.message`. |

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_memory.py
uv run python examples/02_terminal_chat.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 12](../../practice/PRACTICE.md#lesson-12).
