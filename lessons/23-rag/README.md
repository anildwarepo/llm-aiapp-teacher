# Lesson 23: RAG, Answers from Your Documents

**You will learn:** how to connect search and the model, with answers you can check.

## The prompt

You found the best chunks. Now build a prompt from them:

```text
Answer the question using only the sources below.
If the answer isn't there, say "I don't know."
After each fact, write its source in square brackets.

Sources:
[clubs.md] Clubs Guide: Art Club
Art Club meets on Mondays in Room 203 with Ms. Moreau...

Question: When is Art Club?
```

Each line has a job:

| Part | Why |
|---|---|
| "only the sources" | keeps the model from using half-remembered facts |
| "I don't know" | gives it a way out, so it doesn't make something up |
| `[clubs.md]` | lets the reader check the answer |

## The whole thing

```python
from aikit import ask
from aikit.index import search

def answer(question):
    hits = search(question, count=3)
    sources = "\n\n".join(f"[{hit['source']}] {hit['text']}" for hit in hits)
    return ask(f"Answer only from the sources.\n\nSources:\n{sources}\n\nQuestion: {question}")

print(answer("When is Art Club?"))
```

Ten lines! Most of the work was done before anyone asked.

## When it goes wrong

Always look at the chunks **first**. There are two kinds of mistakes:

| Problem | How to tell | Try |
|---|---|---|
| **Search** missed it | the answer isn't in the chunks | other chunk sizes, more chunks, a better embedding model |
| **The model** missed it | it's in the chunks, but the answer is wrong | a clearer prompt, fewer chunks, a better model |

## Questions that build on each other

"When is Art Club?" - "Who leads **it**?" The search for "Who leads it?" finds nothing useful. The fix: first ask the model to rewrite the question so it makes sense alone ("Who leads Art Club?"), then search with that.

## What RAG can't do

"How many clubs are there in total?" needs **all** the documents, not the best 3 chunks. Counting and adding up are jobs for a database. That's Part 6!

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_rag_step_by_step.py
uv run python examples/02_with_and_without.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 23](../../practice/PRACTICE.md#lesson-23).
