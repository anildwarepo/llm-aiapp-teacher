# LESSON 16 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_join(pieces):
    """Exercise 1: Put all the pieces of a streamed answer together into one text."""
    todo()


def ex2_should_retry(code):
    """Exercise 2: Is it worth trying again? True for 429 and for 500 or more."""
    todo()


def ex3_waits(tries):
    """Exercise 3: Give back a list of waiting times that double: for 4 it's [1, 2, 4, 8]."""
    todo()


def ex4_kind_message(code):
    """Exercise 4: 429 is "Too many questions. Please wait a minute."
    500 or more is "The AI is having a break. Try again soon."
    Anything else is "Something went wrong. Please tell an adult."."""
    todo()


def ex5_words(text):
    """Exercise 5: Make your own stream! Use yield to hand out the words one at a time."""
    todo()


def ex6_retry(ask, question, sleep, tries=3):
    """Exercise 6 (challenge): Call ask(question). After a ConnectionError, call
    sleep(1), then sleep(2), then sleep(4)... and try again. After the last try,
    don't sleep. Raise the error instead, so the caller knows about it."""
    todo()
