# Lesson 18: Embeddings

**You will learn:** how a computer can tell that "puppy" is close to "dog", using only numbers.

## Meaning as a place on a map

On a map, two numbers tell you where a city is. Cities with similar numbers are close together.

An **embedding** does this for meaning. An embedding model turns a text into a list of numbers. Texts that *mean* similar things get similar numbers, even if they share no words:

- "I lost my dog" and "My puppy ran away" are close.
- "I lost my dog" and "Two plus two is four" are far apart.

A list of numbers like this is called a **vector**. A map has 2 numbers. Embeddings have hundreds, because meaning has many directions.

```python
from aikit import embed

vectors = embed(["dog", "puppy", "pizza"])
print(len(vectors), "vectors with", len(vectors[0]), "numbers each")
```

An embedding model doesn't write text. It only makes vectors, so it's small, fast and cheap.

## How close are two vectors?

We compare the **direction** they point in. This is **cosine similarity**:

| Result | Means |
|---|---|
| 1 | same direction, same meaning |
| about 0 | nothing to do with each other |

You need two small steps:

```python
def dot(a, b):
    """Multiply the pairs and add everything up."""
    return sum(x * y for x, y in zip(a, b))

def length(a):
    return dot(a, a) ** 0.5     # ** 0.5 is the square root

def similarity(a, b):
    return dot(a, b) / (length(a) * length(b))

print(similarity([1, 2], [2, 4]))   # about 1: same direction
print(similarity([1, 0], [0, 1]))   # 0: a right angle
```

`zip` walks through two lists side by side.

## Different models

| Model | Where it runs | Numbers | Cost |
|---|---|---|---|
| `toy` (in this course) | your computer | 256 | free. It only compares words! |
| `all-MiniLM-L6-v2` | your computer | 384 | free, 80 MB download |
| `text-embedding-3-small` | OpenAI, Foundry | 1,536 | $0.02 per million tokens |
| `text-embedding-3-large` | OpenAI, Foundry | 3,072 | $0.13 per million tokens |

More numbers can hold finer meaning, but they need more space and time. Start small.

**The golden rule:** never compare vectors from two different models. It's like mixing up two maps with different scales. If you switch models, you have to embed everything again.

## Pick your model

In your `.env` file, set `EMBED_PROVIDER` to `toy`, `local` or `provider`. We suggest `local`. The first time, it downloads the model, so you need the internet once.

Claude has no embedding model, so use `local` with it.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_close_or_far.py
uv run python examples/02_compare_models.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 18](../../practice/PRACTICE.md#lesson-18).
