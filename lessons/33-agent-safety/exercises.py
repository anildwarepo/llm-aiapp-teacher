# LESSON 33 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo
from pathlib import Path


def ex1_needs_ok(name):
    """Exercise 1: True if the tool's name starts with send_, delete_ or buy_"""
    todo()


def ex2_too_dangerous(reads_strangers, sees_private, can_send):
    """Exercise 2: The rule "never all three". Each input is True or False.
    True if all three are True."""
    todo()


def ex3_run_with_ok(name, action, approve):
    """Exercise 3: If the tool needs an OK (exercise 1) and approve(name) is not True, give back
    "Stopped". Otherwise give back action()."""
    todo()


def ex4_read_fenced(folder, name):
    """Exercise 4: Read a text file, but only from inside the folder. If the real path is
    outside, or the file doesn't exist, give back "Not allowed"."""
    todo()


def ex5_budget(costs, limit):
    """Exercise 5 (challenge): costs is a list with the price of each step. The agent must stop
    BEFORE a step that would go over the limit. Give back how many steps it can do."""
    todo()
