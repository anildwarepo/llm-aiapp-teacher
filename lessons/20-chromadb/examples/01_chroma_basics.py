import chromadb

from aikit import embed, embed_model_name

db = chromadb.PersistentClient(path="output/chroma")
notes = db.get_or_create_collection(
    f"notes-{embed_model_name()}", embedding_function=None, metadata={"hnsw:space": "cosine"}
)
print("In the store at the start:", notes.count())

items = [
    ("lunch-1", "Pizza is served on Fridays.", "lunch"),
    ("lunch-2", "The kitchen does not use peanuts.", "lunch"),
    ("rules-1", "Phones stay in your locker all day.", "rules"),
    ("rules-2", "Hats are fine outside, but not in class.", "rules"),
]
texts = [text for _, text, _ in items]
notes.upsert(
    ids=[id for id, _, _ in items],
    documents=texts,
    embeddings=embed(texts),
    metadatas=[{"topic": topic} for _, _, topic in items],
)
print("After upsert:", notes.count())

found = notes.query(query_embeddings=embed(["Can I wear a cap?"]), n_results=2)
for text, distance in zip(found["documents"][0], found["distances"][0]):
    print(f"  {1 - distance:.2f}  {text}")

# TRY IT: run this again. The store starts with 4 now, and it still ends with 4!
