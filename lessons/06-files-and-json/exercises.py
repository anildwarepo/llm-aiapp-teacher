# LESSON 6 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo
import csv
import json
from pathlib import Path


def ex1_to_json(data):
    """Exercise 1: Turn a dictionary into JSON text."""
    todo()


def ex2_name_from_json(text):
    """Exercise 2: The text is JSON with a key "name". Give back the name."""
    todo()


def ex3_save(path, text):
    """Exercise 3: Write the text to the file, then read it again
    and give back what you read."""
    todo()


def ex4_word_count(path):
    """Exercise 4: How many words are in the file?"""
    todo()


def ex5_total(lines):
    """Exercise 5: lines is CSV with the columns item and price.
    Add up the prices. They are whole numbers."""
    todo()


def ex6_add_message(path, role, content):
    """Exercise 6 (challenge): The file holds a JSON list of messages, or
    doesn't exist yet. Add a message, save the file, and give back the list."""
    todo()
