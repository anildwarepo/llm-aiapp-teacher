# Lesson 19: Vector Search

**You will learn:** how to search by meaning, by building your own tiny search engine.

## Two ways to search

| | Keyword search | Vector search |
|---|---|---|
| Looks for | the same **words** | the same **meaning** |
| "Can I use my mobile?" finds "Phones stay in your locker" | no | yes |
| Good for | names, codes like `B-114` | questions in everyday words |

Big apps often use both. That's called **hybrid search**.

## Four steps

1. **Before** anyone asks: turn every document into a vector, and store it with its text.
2. Turn the **question** into a vector, with the same model.
3. Compare it with all stored vectors.
4. Give back the best few. "The best 3" is written as **top k**, with k = 3.

A place that stores vectors and finds the closest ones is a **vector store**. Yours fits into 20 lines:

```python
from aikit import embed

store = []  # a list of dictionaries

def add(text):
    store.append({"text": text, "vector": embed([text])[0]})

def search(question, k=1):
    target = embed([question])[0]
    def score(item):
        return sum(x * y for x, y in zip(target, item["vector"]))
    return sorted(store, key=score, reverse=True)[:k]

add("Phones stay in your locker.")
add("Pizza is served on Fridays.")
print(search("When is pizza day?")[0]["text"])
```

`sorted(..., key=score)` calls `score` for every item and sorts by the result.

## The best match may still be bad

A search **always** finds something, even for nonsense questions. Look at the score. If even the best score is low, it's better to say "I found nothing". The right limit depends on the model, so try some questions and see.

## Is this fast enough?

For a few thousand texts, comparing everything is fine. With millions, you need a vector database (Lesson 20).

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_my_vector_store.py
uv run python examples/02_keyword_or_vector.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 19](../../practice/PRACTICE.md#lesson-19).
