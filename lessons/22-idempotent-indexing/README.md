# Lesson 22: Indexing That You Can Run Again

**You will learn:** how to load documents into a vector store without doubles, leftovers or wasted money.

## The problem

Here's a simple indexer: cut every file, embed every chunk, add everything. It works once. But what happens on day two?

- You run it again: everything is in there **twice**.
- You edited a file: the old text is **still** there, next to the new one.
- You deleted a file: your app keeps **quoting** it.
- Nothing changed: you **pay** for all the embeddings again.

## Idempotent

A long word for a simple idea: **doing it twice gives the same result as doing it once.** The button for the elevator is idempotent. Press it ten times, and one elevator comes.

## Four tricks

**1. Fixed ids.** `clubs.md#0` is always the first chunk of that file. With `upsert`, it gets replaced, not doubled.

**2. A fingerprint.** A **hash** turns any text into a short code. The same text always gives the same code, and changing one letter gives a completely different one:

```python
import hashlib

def fingerprint(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]

print(fingerprint("Pizza is on Friday."))
print(fingerprint("Pizza is on Friday!"))
```

Store it with each chunk. If the file's fingerprint is still the same, skip the file.

**3. Remove what's too much.** If a file had 5 chunks and now has 3, delete numbers 3 and 4.

**4. Remove what's gone.** If a file is in the store but not in the folder, delete its chunks.

## The real one

Open `aikit/index.py` and find the four tricks. Then run it, twice:

```text
uv run python -m aikit.index
uv run python -m aikit.index
```

The first time it says `added`. The second time everything is `skipped`.

There's one more detail. The fingerprint also contains the chunk size. If you change how you cut, the old chunks are out of date too. And each embedding model has its own collection, because their vectors don't mix.

The database for Lesson 25 is idempotent in a simpler way. It's small, so `aikit/database.py` builds it from scratch each time, and swaps it in when it's ready.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_watch_it_work.py
uv run python examples/02_search_the_school.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 22](../../practice/PRACTICE.md#lesson-22).
