# Hints for Lesson 20

**Exercise 1.** An f-string inside a list comprehension with `range(count)`.

**Exercise 2.** `collection.upsert(ids=..., documents=..., embeddings=..., metadatas=...)`. All four lists have the same length.

**Exercise 3.** Remember that the results are lists inside a list, so end with `[0]`.

**Exercise 4.** Add `where={"source": source}`. You need `[0]` twice.

**Exercise 5.** `1 - distance`, then `round(..., 2)`.

**Exercise 6.** `collection.delete(where=...)`, then `collection.count()`.
