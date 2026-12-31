# LESSON 7 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo
from dataclasses import dataclass


@dataclass
class Reply:
    """What an AI sent back. You don't need to change this class."""

    text: str
    input_tokens: int = 0
    output_tokens: int = 0


def ex1_safe_divide(a, b):
    """Exercise 1: Give back a divided by b. If b is 0, give back None. Use try."""
    todo()


def ex2_check_key(key):
    """Exercise 2: If the key is empty, raise a ValueError. Otherwise give back the key."""
    todo()


def ex3_total_tokens(reply):
    """Exercise 3: Add the reply's input_tokens and output_tokens."""
    todo()


def ex4_make_reply(text):
    """Exercise 4: Make a Reply with this text and 5 output tokens."""
    todo()


def ex5_ask_safely(ask, question):
    """Exercise 5: Call ask(question) and give back the answer.
    If it raises a ConnectionError, give back "Sorry, try again later."."""
    todo()


def ex6_try_three_times(ask, question):
    """Exercise 6 (challenge): Call ask(question). If it raises a
    ConnectionError, try again, up to 3 times in total. Then give back None."""
    todo()
