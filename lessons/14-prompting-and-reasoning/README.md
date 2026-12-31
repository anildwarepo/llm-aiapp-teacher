# Lesson 14: Prompting and Chain of Thought

**You will learn:** how to write instructions that work, and how to get a model to think step by step.

## A good prompt

A **prompt** is what you write to the model. Imagine a smart helper who started today and knows nothing about you. What do they need?

| Part | Example |
|---|---|
| **Task** | Write a quiz about volcanoes. |
| **Context** | It's for grade 8. We've just learned about plate tectonics. |
| **Format** | 3 questions, each with 4 choices. Mark the right one with *. |
| **Limits** | Only use facts from the text below. If something isn't there, say so. |

"Write about volcanoes" gives you something. The version above gives you what you **want**.

## Show examples

Giving examples is called **few-shot prompting**. It's the fastest way to explain a format:

```text
Sort each message into: lunch, sports, other.

Message: When is soccer practice?
Topic: sports

Message: Is there a vegetarian pizza?
Topic: lunch

Message: Where is my locker?
Topic:
```

With no examples at all, it's called **zero-shot**.

## Mark where data begins and ends

Put text from users or files between clear marks, so the model can tell it apart from your instructions:

```text
Summarize the text between the <text> tags in one sentence.
<text>
...
</text>
```

## Chain of thought

Hard problems need steps, for you and for a model. If it has to answer right away, it guesses. If it writes the steps first, each step helps with the next one. That's called **chain of thought**:

```text
A class has 3 packs of 4 pens. They lose 5. How many pens are left?
Think step by step. Then write the result on the last line as "Answer: ...".
```

- Older and smaller models get much better at math and logic this way.
- **Reasoning models** do this by themselves, in hidden thinking. For them, a simple clear question is best, and `reasoning_effort` sets how hard they think.
- The steps cost output tokens, and they can be wrong. They look like an explanation, but always check the result.
- The fixed last line makes it easy for your program to find the answer.

## Prompting is testing

Your first prompt is never your best. Change **one** thing, try it on several questions, compare, and keep what works. Lesson 24 shows how to do that properly.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_better_prompts.py
uv run python examples/02_chain_of_thought.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 14](../../practice/PRACTICE.md#lesson-14).
