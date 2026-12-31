"""Reads the documents, cuts them up, embeds them and stores them in ChromaDB.

    uv run python -m aikit.index            index what changed
    uv run python -m aikit.index --reset    start over

It is IDEMPOTENT: run it once or ten times, and the result is the same.
Files that didn't change are skipped, edited files are updated, and deleted
files are removed. Lessons 21 and 22 build this step by step.
"""

import hashlib
import re
import sys
from pathlib import Path

from .config import ROOT
from .embeddings import embed, embed_model_name

DOCS = ROOT / "data" / "docs"
STORE = ROOT / "storage" / "chroma"
MAX_LETTERS = 700


def split(text, max_letters=MAX_LETTERS):
    """Cut a document at its ## headings, and long sections at paragraphs.

    Every chunk starts with the document's title and its heading, so it still
    makes sense when it's all alone.
    """
    title = next((line[2:].strip() for line in text.splitlines() if line.startswith("# ")), "")
    chunks = []
    for section in re.split(r"\n(?=## )", re.sub(r"^# .*\n", "", text.strip(), count=1)):
        heading, body = "", section.strip()
        if body.startswith("## "):
            heading, _, body = body[3:].partition("\n")
        label = f"{title}: {heading.strip()}" if heading else title
        piece = ""
        for paragraph in filter(None, (p.strip() for p in body.split("\n\n"))):
            if piece and len(piece) + len(paragraph) > max_letters:
                chunks.append(f"{label}\n{piece}")
                piece = ""
            piece = f"{piece}\n{paragraph}".strip()
        if piece:
            chunks.append(f"{label}\n{piece}")
    return chunks


def collection(store=STORE):
    """Open the vector store. Each embedding model gets a collection of its own."""
    import chromadb
    from chromadb.config import Settings

    name = "school-" + re.sub(r"[^a-zA-Z0-9]+", "-", embed_model_name()).strip("-").lower()
    db = chromadb.PersistentClient(path=str(store), settings=Settings(anonymized_telemetry=False))
    return db.get_or_create_collection(name, embedding_function=None, metadata={"hnsw:space": "cosine"})


def fingerprint(text):
    """A short code that changes if the text (or the way we cut it) changes."""
    return hashlib.sha256(f"{MAX_LETTERS}|{text}".encode()).hexdigest()[:16]


def index(docs=DOCS, store=STORE):
    """Make the vector store match the folder. Returns what happened."""
    chunks = collection(store)
    result = {"added": 0, "updated": 0, "skipped": 0, "removed": 0}

    # What is in the store right now?  {file: {chunk id: fingerprint}}
    stored = {}
    saved = chunks.get(include=["metadatas"])
    for id, info in zip(saved["ids"], saved["metadatas"]):
        stored.setdefault(info["source"], {})[id] = info["fingerprint"]

    files = {path.name: path.read_text(encoding="utf-8") for path in sorted(Path(docs).glob("*.md"))}
    for name, text in files.items():
        code = fingerprint(text)
        pieces = split(text)
        ids = [f"{name}#{number}" for number in range(len(pieces))]
        old = stored.get(name, {})
        if old == dict.fromkeys(ids, code):
            result["skipped"] += 1  # nothing changed, so don't pay to embed it again
            continue
        if pieces:
            info = [{"source": name, "fingerprint": code} for _ in pieces]
            chunks.upsert(ids=ids, documents=pieces, embeddings=embed(pieces), metadatas=info)
        extra = sorted(set(old) - set(ids))  # the file got shorter
        if extra:
            chunks.delete(ids=extra)
        result["updated" if old else "added"] += 1

    for name in set(stored) - set(files):
        chunks.delete(ids=list(stored[name]))
        result["removed"] += 1
    return result


def search(question, count=3, store=STORE):
    """The chunks closest in meaning: a list of {source, text, score}."""
    chunks = collection(store)
    if chunks.count() == 0:
        index(store=store)
    found = chunks.query(query_embeddings=embed([question]), n_results=count)
    return [
        {"source": info["source"], "text": text, "score": round(1 - distance, 3)}
        for text, info, distance in zip(found["documents"][0], found["metadatas"][0], found["distances"][0])
    ]


if __name__ == "__main__":
    if "--reset" in sys.argv:
        kept = collection()
        ids = kept.get(include=[])["ids"]
        if ids:
            kept.delete(ids=ids)
    print(f"Embedding model: {embed_model_name()}")
    print(index())
    print(f"The store now holds {collection().count()} chunks.")
