# Lesson 9: Tokens and Context Windows

**You will learn:** how a model reads text, and how much it can read at once.

## Tokens

A model doesn't see letters or words. It sees **tokens**: common pieces of text, each with a number.

| Text | Might be split into |
|---|---|
| `cat` | `cat` (1 token) |
| `unbelievable` | `un` `believ` `able` (3 tokens) |
| `Hello, world!` | `Hello` `,` ` world` `!` (4 tokens) |

A rough rule for English: **1 token is about 4 letters, and 100 tokens are about 75 words.** Other languages, code and emoji often need more. Every model splits text in its own way, so counts differ.

This is also why models can be bad at counting the letters in a word. They never see the letters!

## Input and output tokens

- **Input tokens**: everything you send. The rules, the whole chat so far, your documents and your question.
- **Output tokens**: everything the model writes. Many models "think" before they answer, and those hidden thinking tokens count as output too.

The API tells you both numbers after every call.

## The context window

The **context window** is the most tokens a model can handle at once, input and output together. Think of it as the model's desk: what's on the desk, it can use. What isn't on the desk doesn't exist.

| Window | About as much as |
|---|---|
| 8,000 tokens | a long essay |
| 128,000 tokens | a whole novel |
| 1,000,000 tokens | about ten novels |

Many models from 2026 have 1,000,000 tokens. So why not send everything, every time?

- **Cost:** you pay for every token, in every call.
- **Speed:** more to read means a slower answer.
- **Focus:** important facts get lost in a giant pile.

## Models don't remember

Each call starts with an empty desk. A chatbot seems to remember because the app sends the **whole conversation again** each time. So long chats grow, and at some point you have to choose:

1. Drop the oldest messages (this lesson).
2. Replace them with a short summary (Lesson 30).
3. Search for only the parts that matter. That's RAG (Part 5)!

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_toy_tokenizer.py
uv run python examples/02_growing_chat.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 9](../../practice/PRACTICE.md#lesson-9).
