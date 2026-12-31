# LESSON 34 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_choose(clear_rules, needs_documents, needs_counting):
    """Exercise 1: Give back "code" for clear rules, then "sql" if it needs counting, then "rag"
    if it needs documents, and "prompt" for everything else. Check them in this order."""
    todo()


def ex2_missing_plan(plan):
    """Exercise 2: plan is a dictionary. Give back a list of the parts that are missing or empty.
    The parts are "who", "input", "output", "data", "test" and "cost"."""
    todo()


def ex3_cheapest_good(models, minimum):
    """Exercise 3: models is a list of {"name", "score", "price"}. Give back the name of the
    cheapest one with a score of at least minimum, or None."""
    todo()


def ex4_route(question, ways, default):
    """Exercise 4: ways is a list of (word, function). Find the first word that's in the question
    (ignore big letters) and give back its function(question). If none fits, use default(question)."""
    todo()


def ex5_try_in_order(question, ways, is_good):
    """Exercise 5 (challenge): ways is a list of functions, the cheapest first. Call them one after the
    other until is_good(answer) is True, and give back that answer. If none is good, give back None."""
    todo()
