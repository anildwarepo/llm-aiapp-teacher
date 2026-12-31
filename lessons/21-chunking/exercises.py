# LESSON 21 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_by_length(text, size):
    """Exercise 1: Cut the text into pieces of size letters. The last one can be shorter."""
    todo()


def ex2_paragraphs(text):
    """Exercise 2: Cut the text at empty lines ("\\n\\n"). Remove spaces around each
    piece, and leave out the empty ones."""
    todo()


def ex3_overlap(words, size, overlap):
    """Exercise 3: words is a list. Make chunks of size words, where each chunk begins
    with the last overlap words of the one before. Stop when a chunk reaches the end.
    For 5 words, size 3 and overlap 1: [a b c], [c d e]"""
    todo()


def ex4_label(title, heading, text):
    """Exercise 4: Give back "title: heading", a new line, and the text."""
    todo()


def ex5_sections(text):
    """Exercise 5 (challenge): Give back a dictionary {heading: text}. A heading is a
    line that starts with "## ". Skip everything before the first heading. Join the lines
    of a section with spaces, and leave out empty lines."""
    todo()
