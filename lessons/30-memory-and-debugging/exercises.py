# LESSON 30 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo
import json
from pathlib import Path


def ex1_split(messages, keep):
    """Exercise 1: Give back three things: the first message, the old messages in between,
    and the last keep messages."""
    todo()


def ex2_shrink(messages, keep, summarize):
    """Exercise 2: If there are no old messages, give back messages. Otherwise give back: the first
    message, a user message with "Summary: " and summarize(old), then the last ones."""
    todo()


def ex3_save_note(path, note):
    """Exercise 3: Add the note to the end of the file, on a line of its own.
    Open the file with "a" to append."""
    todo()


def ex4_read_notes(path):
    """Exercise 4: Give back a list of all notes, or [] if the file doesn't exist."""
    todo()


def ex5_total_tokens(lines):
    """Exercise 5: Each line is JSON with "input_tokens" and "output_tokens".
    Add up all of them."""
    todo()


def ex6_tool_counts(lines):
    """Exercise 6 (challenge): Each line is JSON with "tools_asked_for", a list like
    [{"name": "search", "args": {}}]. Count how often each tool was used."""
    todo()
