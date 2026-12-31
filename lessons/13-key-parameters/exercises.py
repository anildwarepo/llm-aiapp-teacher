# LESSON 13 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_settings_for(job):
    """Exercise 1: Give back the settings as a dictionary with "temperature":
    0 for "facts", 0.9 for "story", and 0.5 for anything else."""
    todo()


def ex2_was_cut(finish_reason):
    """Exercise 2: True if the answer was cut off."""
    todo()


def ex3_most_likely(chances):
    """Exercise 3: Temperature 0 always takes the favorite. chances is like
    {"dog": 0.6, "cat": 0.4}. Give back the word with the highest chance."""
    todo()


def ex4_apply_stop(text, stop):
    """Exercise 4: Give back only the text before the stop text.
    If the stop text isn't there, give back everything."""
    todo()


def ex5_top_p(chances, p):
    """Exercise 5 (challenge): Go through the words from the highest chance to
    the lowest. Collect words until their chances add up to at least p.
    Give back the list of words."""
    todo()
