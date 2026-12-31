# LESSON 9 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_guess_tokens(text):
    """Exercise 1: Guess the tokens: letters divided by 4, rounded, but at least 1."""
    todo()


def ex2_total(messages):
    """Exercise 2: Guess the tokens for all messages together.
    Each message is a dictionary with "content"."""
    todo()


def ex3_fits(messages, window, answer_space):
    """Exercise 3: True if the messages AND answer_space tokens for the answer
    fit into the window."""
    todo()


def ex4_last_messages(messages, count):
    """Exercise 4: Keep the first message (the rules) and the last count messages.
    If there aren't more than that, give back all of them."""
    todo()


def ex5_trim(messages, limit):
    """Exercise 5 (challenge): Give back a new list that is at most limit tokens.
    Keep the first message (the rules) and remove the oldest ones after it.
    Always keep the last message too."""
    todo()
