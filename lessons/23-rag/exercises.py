# LESSON 23 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_format_source(hit):
    """Exercise 1: hit is {"source": "a.md", "text": "Hello"}. Give back: [a.md] Hello"""
    todo()


def ex2_prompt(question, hits):
    """Exercise 2: Give back "Sources:", a new line, all formatted hits with an empty
    line between them, an empty line, and "Question: ..."."""
    todo()


def ex3_answer(question, search, ask):
    """Exercise 3: search(question) gives a list of hits, best first. Each has a "score".
    If there are no hits, or the best score is under 0.2, give back "I don't know."
    without calling ask. Otherwise give back ask(your prompt)."""
    todo()


def ex4_unique_sources(hits):
    """Exercise 4: Give back a list of the sources without doubles, in the same order."""
    todo()


def ex5_fake_sources(answer, hits):
    """Exercise 5 (challenge): Models can even make up sources! Give back a list of names
    in [square brackets] in the answer that are not the source of any hit."""
    todo()
