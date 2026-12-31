# Lesson 20: A Real Vector Database

**You will learn:** how to use ChromaDB, which runs on your own computer with no account and no server.

## Why not keep my own?

Your store from Lesson 19 works. A **vector database** adds:

- **Speed.** It uses a clever map of neighbors, so it doesn't have to compare everything.
- **Saving.** Everything is on your disk and still there tomorrow.
- **Filters.** "Only search in the library guide."
- **Updates.** Change or remove one item without starting over.

| Tool | What it is |
|---|---|
| **ChromaDB** | a database in a folder. We use this one |
| **FAISS** | a very fast search library. It doesn't store your texts |
| pgvector, Azure AI Search, Pinecone, Qdrant... | for big apps with many users |

The ideas are the same everywhere.

## The basics

```python
import chromadb
from aikit import embed

db = chromadb.PersistentClient(path="output/my_store")
notes = db.get_or_create_collection("notes", embedding_function=None, metadata={"hnsw:space": "cosine"})

texts = ["Pizza is on Friday.", "Phones stay in lockers."]
notes.upsert(
    ids=["lunch-1", "phones-1"],
    documents=texts,
    embeddings=embed(texts),
    metadatas=[{"topic": "lunch"}, {"topic": "rules"}],
)

found = notes.query(query_embeddings=embed(["When is pizza day?"]), n_results=1)
print(found["documents"][0][0])
```

- A **collection** is like a table, or a folder.
- Each item has an **id**, its text, its vector and **metadata** (extra facts, like where it came from).
- `embedding_function=None` means that we make the vectors ourselves with `embed`.
- `"hnsw:space": "cosine"` picks the way to compare from Lesson 18.

## upsert

**Upsert** = **up**date or in**sert**. If the id is new, it's added. If it exists, it's replaced. So running the same program twice doesn't give you everything twice. That matters a lot in Lesson 22!

## Reading the results

You can ask several questions at once, so the results are lists **inside** a list. For one question, use `[0]`.

Chroma gives you a **distance**, not a similarity. Small is good! With cosine: `similarity = 1 - distance`.

## Common mistakes

| You see | Fix |
|---|---|
| `Collection expecting embedding with dimension of 384, got 256` | You switched embedding models. Use a new collection name. |
| Everything is in there twice | Your ids change each time. Use fixed ids and `upsert`. |

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_chroma_basics.py
uv run python examples/02_filters.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 20](../../practice/PRACTICE.md#lesson-20).
