"""Turn text into lists of numbers (Lesson 18).

    toy       instant and offline. It only matches words, so it isn't smart.
    local     a real model (all-MiniLM-L6-v2) on your computer. Downloads 80 MB once.
    provider  your AI provider's embedding model
"""

import hashlib
import re
from functools import lru_cache

import numpy as np

from .config import SetupError, client, provider, setting

TOY_SIZE = 256
SMALL_WORDS = set("a an and are at be by can do does for from how i in is it many me much my of on or "
                  "the there this to was what when where which who will with you your".split())


def kind():
    name = setting("EMBED_PROVIDER", "toy").lower() or "toy"
    if name not in ("toy", "local", "provider"):
        raise SetupError(f"EMBED_PROVIDER={name} is not a choice. Look at .env.example.")
    if name == "provider" and provider() in ("practice", "claude"):
        raise SetupError(f"{provider()} has no embedding model. Set EMBED_PROVIDER=local.")
    return name


def embed_model_name():
    """Vectors from different models don't mix, so we always note the name."""
    if kind() == "toy":
        return "toy"
    if kind() == "local":
        return "all-MiniLM-L6-v2"
    return setting("EMBED_MODEL") or "text-embedding-3-small"


def embed(texts):
    """A list of texts in, a list of vectors out (each one is a list of numbers)."""
    if isinstance(texts, str):
        raise TypeError("embed needs a LIST of texts, like embed(['hello'])")
    if not texts:
        return []
    if kind() == "toy":
        return [_toy(text) for text in texts]
    if kind() == "local":
        return [[float(n) for n in vector] for vector in _local_model()(list(texts))]
    vectors = []
    for i in range(0, len(texts), 100):  # providers limit how much you can send at once
        answer = client().embeddings.create(model=embed_model_name(), input=list(texts[i : i + 100]))
        vectors += [item.embedding for item in sorted(answer.data, key=lambda item: item.index)]
    return vectors


@lru_cache
def _local_model():
    from chromadb.utils.embedding_functions import ONNXMiniLM_L6_V2

    return ONNXMiniLM_L6_V2(preferred_providers=["CPUExecutionProvider"])


def _toy(text):
    """Each word adds 1 to a spot picked by its letters. Same words = same spots."""
    vector = np.zeros(TOY_SIZE)
    for word in re.findall(r"[a-z0-9]+", text.lower()):
        if word in SMALL_WORDS:
            continue
        if len(word) > 3 and word.endswith("s"):
            word = word[:-1]  # clubs -> club
        spot = int(hashlib.md5(word.encode()).hexdigest(), 16) % TOY_SIZE
        vector[spot] += 1
    length = np.linalg.norm(vector)
    if length == 0:
        vector[0] = length = 1.0  # no useful words
    return (vector / length).tolist()
