import uuid

import chromadb
import pytest

from aikit import embed


@pytest.fixture
def collection():
    db = chromadb.EphemeralClient()  # lives in memory only
    name = f"test-{uuid.uuid4().hex[:12]}"
    yield db.create_collection(name, embedding_function=None, metadata={"hnsw:space": "cosine"})
    db.delete_collection(name)


@pytest.fixture
def full(collection):
    """A collection that already has two sources in it."""
    for source, texts in {"lunch.md": ["pizza friday", "taco tuesday"], "rules.md": ["phone locker"]}.items():
        collection.add(
            ids=[f"{source}#{i}" for i in range(len(texts))],
            documents=texts,
            embeddings=embed(texts),
            metadatas=[{"source": source}] * len(texts),
        )
    return collection


def test_ex1(my):
    assert my.ex1_ids("lunch.md", 3) == ["lunch.md#0", "lunch.md#1", "lunch.md#2"]


def test_ex2(my, collection):
    my.ex2_save(collection, "a.md", ["one", "two"], embed)
    my.ex2_save(collection, "a.md", ["one", "two"], embed)
    assert collection.count() == 2, "Saving twice must not store everything twice"
    saved = collection.get(ids=["a.md#1"])
    assert saved["documents"] == ["two"] and saved["metadatas"] == [{"source": "a.md"}]


def test_ex3(my, full):
    assert my.ex3_search(full, "when is pizza", 1, embed) == ["pizza friday"]
    assert len(my.ex3_search(full, "when is pizza", 2, embed)) == 2


def test_ex4(my, full):
    assert my.ex4_search_in(full, "pizza", "rules.md", embed) == "phone locker"


def test_ex5(my):
    assert my.ex5_similarities([0.0, 0.25]) == [1.0, 0.75]


def test_ex6(my, full):
    assert my.ex6_forget(full, "lunch.md") == 1
