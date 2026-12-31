# LESSON 22 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo
import hashlib


def ex1_fingerprint(text):
    """Exercise 1: Give back the first 8 letters of the sha256 hexdigest of the text."""
    todo()


def ex2_needs_work(name, text, stored):
    """Exercise 2: stored is a dictionary {file name: fingerprint}. True if the file
    is new, or if its fingerprint is different now."""
    todo()


def ex3_gone(files, stored):
    """Exercise 3: files is {name: text}, stored is {name: fingerprint}. Give back a
    sorted list of names that are stored but no longer in files."""
    todo()


def ex4_extra_ids(name, old_count, new_count):
    """Exercise 4: A file had old_count chunks and now has new_count. Which ids must be
    deleted? For ("a.md", 4, 2): ["a.md#2", "a.md#3"]. If it grew, give back []."""
    todo()


def ex5_sync(files, stored, embed_file):
    """Exercise 5 (challenge): Make stored match files. Call embed_file(name) only for
    new or changed files, and store their new fingerprint. Remove files that are gone.
    Give back how many files you embedded."""
    todo()
