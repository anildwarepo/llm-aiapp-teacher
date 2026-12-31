# Lesson 21: Chunking

**You will learn:** what RAG is, and how to cut documents into useful pieces.

## What is RAG?

The model has never seen your school's handbook. But you can put the right page in front of it! **RAG** stands for **Retrieval-Augmented Generation**:

1. **Retrieval:** search your documents for the parts that fit the question.
2. **Augmented:** add those parts to the prompt.
3. **Generation:** the model writes the answer from them.

It's an open-book test. The model doesn't have to remember anything. It only has to read.

```text
BEFORE:  documents -> cut into chunks -> embed -> vector store
LATER:   question  -> embed -> find the best chunks -> prompt -> model -> answer
```

This lesson is about cutting, Lesson 22 about storing, and Lesson 23 about answering.

## Why cut?

- One vector for a whole book is a blur. A vector for one topic is sharp.
- You pay for every token you send, so send one page, not fifty.

A piece is called a **chunk**.

## How big?

| Too small | Too big |
|---|---|
| "It starts at 2:30." What does? | The answer is hidden in a wall of text. |

About 100 to 400 words is a good start. Then test (Lesson 24).

## Three ways to cut

1. **By length:** every 500 letters. Simple, but it cuts sentences in half.
2. **With overlap:** each chunk repeats the end of the one before, so nothing gets lost at the cut.
3. **By structure:** at headings and paragraphs. The writer already sorted it for you! This is usually the best.

## Keep the context

In our clubs guide, one section says "It starts at 2:30". The word "Garden Club" is only in the heading. So we put the title and the heading at the top of every chunk:

```text
Clubs Guide: Garden Club
Garden Club meets on Wednesdays behind the gym with Mr. Silva...
```

This small trick improves search a lot.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_three_ways.py
uv run python examples/02_look_at_chunks.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 21](../../practice/PRACTICE.md#lesson-21).
