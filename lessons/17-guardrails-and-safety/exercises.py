# LESSON 17 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo
import re


def ex1_too_long(text, limit):
    """Exercise 1: True if the text has more letters than the limit."""
    todo()


def ex2_blocked(text, words):
    """Exercise 2: True if any of the words is in the text. Ignore big and small letters."""
    todo()


def ex3_hide_emails(text):
    """Exercise 3: Replace every email address with [EMAIL].
    The pattern is r"[\\w.+-]+@[\\w-]+\\.\\w+" and you need re.sub."""
    todo()


def ex4_guard(ask, text, words):
    """Exercise 4: If the text is blocked (exercise 2), give back "I can't help with that."
    without calling ask. Otherwise hide the emails, call ask with the safe text, and
    give back the answer."""
    todo()


def ex5_check_answer(answer, secrets):
    """Exercise 5: If the answer contains any of the secrets, give back
    "[removed]". Otherwise give back the answer."""
    todo()


def ex6_count_strikes(messages, words, limit):
    """Exercise 6 (challenge): messages is a list of texts from one user. Give back
    True if at least limit of them are blocked."""
    todo()
