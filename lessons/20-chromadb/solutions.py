# LESSON 20 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_ids(source, count):
    """Exercise 1: Fixed ids! For "lunch.md" and 3, give back
    ["lunch.md#0", "lunch.md#1", "lunch.md#2"]."""
    return [f"{source}#{number}" for number in range(count)]


def ex2_save(collection, source, texts, embed):
    """Exercise 2: Upsert the texts into the collection, with the ids from
    exercise 1, their embeddings, and the metadata {"source": source} for each."""
    collection.upsert(
        ids=ex1_ids(source, len(texts)),
        documents=texts,
        embeddings=embed(texts),
        metadatas=[{"source": source} for _ in texts],
    )


def ex3_search(collection, question, k, embed):
    """Exercise 3: Search the collection. Give back the list of the k best texts."""
    found = collection.query(query_embeddings=embed([question]), n_results=k)
    return found["documents"][0]


def ex4_search_in(collection, question, source, embed):
    """Exercise 4: Give back the one best text from this source only. Use where."""
    found = collection.query(query_embeddings=embed([question]), n_results=1, where={"source": source})
    return found["documents"][0][0]


def ex5_similarities(distances):
    """Exercise 5: Turn a list of cosine distances into similarities, rounded to 2 digits."""
    return [round(1 - distance, 2) for distance in distances]


def ex6_forget(collection, source):
    """Exercise 6 (challenge): Delete everything that came from this source, and give
    back how many items are left. collection.delete can use where, too."""
    collection.delete(where={"source": source})
    return collection.count()
