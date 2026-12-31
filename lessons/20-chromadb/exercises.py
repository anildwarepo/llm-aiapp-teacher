# LESSON 20 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_ids(source, count):
    """Exercise 1: Fixed ids! For "lunch.md" and 3, give back
    ["lunch.md#0", "lunch.md#1", "lunch.md#2"]."""
    todo()


def ex2_save(collection, source, texts, embed):
    """Exercise 2: Upsert the texts into the collection, with the ids from
    exercise 1, their embeddings, and the metadata {"source": source} for each."""
    todo()


def ex3_search(collection, question, k, embed):
    """Exercise 3: Search the collection. Give back the list of the k best texts."""
    todo()


def ex4_search_in(collection, question, source, embed):
    """Exercise 4: Give back the one best text from this source only. Use where."""
    todo()


def ex5_similarities(distances):
    """Exercise 5: Turn a list of cosine distances into similarities, rounded to 2 digits."""
    todo()


def ex6_forget(collection, source):
    """Exercise 6 (challenge): Delete everything that came from this source, and give
    back how many items are left. collection.delete can use where, too."""
    todo()
