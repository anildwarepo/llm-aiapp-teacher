# LESSON 24 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_has_fact(answer, fact):
    """Exercise 1: True if the fact is in the answer. Ignore big and small letters."""
    todo()


def ex2_score(results):
    """Exercise 2: results is a list of True and False. Give back the percentage of
    True as a whole number. For [True, False, True] it's 67."""
    todo()


def ex3_hit_rate(tests, search):
    """Exercise 3: Each test has "question" and "source". search(question) gives a list
    of source names. How many tests find the right source, as a percentage?"""
    todo()


def ex4_failures(tests, app):
    """Exercise 4: Each test has "question" and "must_have". app(question) gives an answer.
    Give back a list of the questions whose answer doesn't have the fact."""
    todo()


def ex5_better(tests, old_app, new_app):
    """Exercise 5: Give back "new", "old" or "same": which app fails on fewer tests?"""
    todo()


def ex6_broken_by_change(tests, old_app, new_app):
    """Exercise 6 (challenge): The new app may be better overall, but did it break
    something? Give back the questions that the old app got right and the new one gets wrong."""
    todo()
