# LESSON 11 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_read_settings(text):
    """Exercise 1: Each line looks like NAME=value. Give back a dictionary.
    Skip empty lines and lines that start with #."""
    todo()


def ex2_hide_key(key):
    """Exercise 2: Never print a whole key! Show the first 3 letters, then ***"""
    todo()


def ex3_build_request(model, question):
    """Exercise 3: Give back a dictionary with "model" and "messages".
    messages is a list with one user message."""
    todo()


def ex4_read_response(response):
    """Exercise 4: Get the text out of a response. It looks like this:
    {"choices": [{"message": {"role": "assistant", "content": "Hi!"}}]}"""
    todo()


def ex5_explain_error(code):
    """Exercise 5: Give back "check your key" for 401, "slow down" for 429,
    "try again later" for 500 or more, and "unknown" for anything else."""
    todo()
