# Run example 1 first, so the store has something in it.
import chromadb

from aikit import embed, embed_model_name

db = chromadb.PersistentClient(path="output/chroma")
notes = db.get_or_create_collection(
    f"notes-{embed_model_name()}", embedding_function=None, metadata={"hnsw:space": "cosine"}
)
if notes.count() == 0:
    raise SystemExit("The store is empty. Run example 1 first.")

question = embed(["What is not allowed?"])
for topic in ("lunch", "rules"):
    found = notes.query(query_embeddings=question, n_results=1, where={"topic": topic})
    print(f"Best in {topic}: {found['documents'][0][0]}")

one = notes.get(ids=["rules-1"])
print("By id:", one["documents"][0])

# TRY IT: change the text of rules-1 with upsert, then search again.
