# LESSON 32 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_is_web(server):
    """Exercise 1: Is the server a web address? True if it starts with http:// or https://"""
    todo()


def ex2_allowed(names, only):
    """Exercise 2: Give back the names that are in the list only. If only is None,
    give back all of them."""
    todo()


def ex3_shorten(text, limit):
    """Exercise 3: If the text is longer than limit, cut it there and add "... [cut]".
    Otherwise give it back as it is."""
    todo()


def ex4_titles(results, count):
    """Exercise 4: results is a list of {"title": ..., "contentUrl": ...}. Give back the first
    count of them as text: "title (address)"."""
    todo()


def ex5_load_all(servers, load):
    """Exercise 5 (challenge): load(server) gives a list of tools, or raises an error if the
    server can't be reached. Give back two lists: all tools together, and the servers that failed."""
    todo()
