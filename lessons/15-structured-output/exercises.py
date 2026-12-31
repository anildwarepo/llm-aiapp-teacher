# LESSON 15 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo
import json


def ex1_read(text):
    """Exercise 1: Turn JSON text into a dictionary. Give back None if it isn't
    correct JSON. The error is called json.JSONDecodeError."""
    todo()


def ex2_schema(keys):
    """Exercise 2: Make a schema for a list of keys. All of them are strings, all are
    required, and nothing else is allowed. Look at the README for the shape."""
    todo()


def ex3_missing(data, keys):
    """Exercise 3: Give back a list of the keys that are missing from the dictionary."""
    todo()


def ex4_cut_out(text):
    """Exercise 4: A model wrote "Sure! {...} Hope that helps!". Give back only
    the part from the first { to the last }."""
    todo()


def ex5_ask_for_json(ask, question, keys):
    """Exercise 5 (challenge): Call ask(question). If the answer is correct JSON with
    all the keys, give back the dictionary. If not, try again, up to 3 times in total.
    Then give back None."""
    todo()
