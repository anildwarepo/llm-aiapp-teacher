# LESSON 27 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo
import sqlite3


def ex1_looks_safe(sql):
    """Exercise 1: A first quick check. True if the SQL starts with SELECT or WITH.
    Ignore spaces in front, and big and small letters."""
    todo()


def ex2_open_read_only(path):
    """Exercise 2: The real wall. Give back sqlite3.connect(...) with the address
    file:PATH?mode=ro and uri=True."""
    todo()


def ex3_try_sql(run, sql):
    """Exercise 3: Give back (rows, None) if run(sql) works. If it raises an error,
    give back (None, the error as text)."""
    todo()


def ex4_fix_prompt(question, sql, error):
    """Exercise 4: Give back four lines:
    Question: ...
    Your SQL: ...
    Error: ...
    Write a better query."""
    todo()


def ex5_answer(question, ask, run, tries=3):
    """Exercise 5 (challenge): Call ask(question) to get SQL, and run it. If it fails, call
    ask with the prompt from exercise 4, and run that. Stop after tries queries.
    Give back the rows, or None if nothing worked."""
    todo()
