# Lesson 34: Choosing the Right Approach

**You will learn:** how to plan your own AI app, and where to go next.

## Start simple

Go down this list, and stop at the first thing that works:

| Step | Use it when | Lesson |
|---|---|---|
| **1. No AI** | clear rules, exact math, simple lookups | 3 |
| **2. One good prompt** | writing, explaining, sorting | 14 |
| **3. RAG** | answers from your documents | 23 |
| **4. NL to SQL** | counting and comparing your data | 26 |
| **5. A workflow** | several steps that you know in advance | 29 |
| **6. An agent** | the steps depend on what it finds | 29 |
| **7. Fine-tuning** | a special style or format, with hundreds of examples | below |

Each step down costs more and is harder to test.

## What is fine-tuning?

You take a finished model and train it a bit more with your own examples. It's good for teaching a **style** or a **format**. It's bad for teaching **facts**: they change, and you can't see where an answer came from. For facts, use RAG. Most apps never need fine-tuning.

## Choosing a model

1. Collect 20 test questions (Lesson 24).
2. Try a **small, cheap** model first.
3. Good enough? Done! If not, improve the prompt, then try a bigger one.
4. Think about privacy too. A model on your own computer keeps everything at home.

Leaderboards on the internet don't know your app. Your own test does.

## A plan for your app

Answer these before you write any code:

1. **Who** is it for, and what problem does it solve?
2. What goes **in**, and what comes **out**?
3. Which **data** does it need? Are you allowed to use it?
4. What happens when it's **wrong**? Who gets hurt?
5. How will you **test** it?
6. What does it **cost** each month?

## Where to go next

- **Images and sound:** many models can see pictures and hear.
- **Hosting:** put your app online with a login, a spending limit and an adult's help.
- **Agent frameworks:** libraries that do more of the work, like the OpenAI Agents SDK, the Claude Agent SDK or Microsoft Agent Framework. You already know what's inside them.
- **How models learn:** look for "neural networks" when you like math.

You started with `print("Hello, world!")`. Now you know how AI apps really work. That's more than most adults can say!

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_which_one.py
uv run python examples/02_workflow.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 34](../../practice/PRACTICE.md#lesson-34).
