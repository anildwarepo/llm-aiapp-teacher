# LESSON 26 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_rules(schema):
    """Exercise 1: Give back three lines:
    You write SQLite queries. These are the tables:
    (the schema)
    Answer with one SELECT query and nothing else."""
    todo()


def ex2_clean(text):
    """Exercise 2: Remove ```sql and ``` from the text, and spaces, new lines
    and a semicolon at the ends."""
    todo()


def ex3_answer(question, schema, ask, run):
    """Exercise 3: ask(question, system=rules) gives SQL. Clean it, and give back
    what run(sql) gives you."""
    todo()


def ex4_table(columns, rows):
    """Exercise 4: Make text from a result. The first line has the columns, joined with
    " | ". Then one line for each row in the same way. Values can be numbers!"""
    todo()


def ex5_explain_prompt(question, rows):
    """Exercise 5: Give back a prompt with three lines:
    Question: ...
    Result: ...
    Answer the question in one sentence. Use only the result."""
    todo()


def ex6_same_result(run, first, second):
    """Exercise 6 (challenge): Do two queries give the same rows? run(sql) gives a list of
    rows. The order doesn't matter. If one of them raises an error, give back False."""
    todo()
