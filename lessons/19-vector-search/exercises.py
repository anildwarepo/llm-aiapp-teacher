# LESSON 19 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_add(store, text, embed):
    """Exercise 1: Add a dictionary with "text" and "vector" to the store.
    embed takes a LIST and gives back a list of vectors."""
    todo()


def ex2_score_all(store, target):
    """Exercise 2: Give back a list of (score, text) for every item in the store.
    The score is the dot of target and the item's vector."""
    todo()


def ex3_top(results, k):
    """Exercise 3: results is a list of (score, text). Give back the k best, best first."""
    todo()


def ex4_search(store, question, k, embed):
    """Exercise 4: Put it together! Embed the question, score everything and
    give back the k best."""
    todo()


def ex5_only_good(results, limit):
    """Exercise 5: Give back only the texts whose score is at least limit."""
    todo()


def ex6_hybrid(vector_results, keyword_results):
    """Exercise 6 (challenge): Both are lists of texts, best first. A text gets
    1 point for first place, 1/2 for second, 1/3 for third... from each list.
    Give back all texts, the most points first."""
    todo()
