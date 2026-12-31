# LESSON 14 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_prompt(task, reader, format):
    """Exercise 1: Give back three lines:
    Task: ...
    Reader: ...
    Format: ..."""
    todo()


def ex2_wrap(text):
    """Exercise 2: Put <text> on the line before the text and </text> on the line after."""
    todo()


def ex3_few_shot(examples, message):
    """Exercise 3: examples is a list of pairs: (message, topic). For each pair write
    Message: ...
    Topic: ...
    and at the end write the new message with an empty "Topic:".
    Put all lines together with a newline between them."""
    todo()


def ex4_step_by_step(problem):
    """Exercise 4: Give back the problem, a newline, and then:
    Think step by step. Then write the result on the last line as "Answer: ..."."""
    todo()


def ex5_find_answer(text):
    """Exercise 5: Find the last line that starts with "Answer:" and give back
    what comes after it, without spaces at the ends. Give back None if there's none."""
    todo()


def ex6_vote(ask, question):
    """Exercise 6 (challenge): Models can give different answers each time. Ask 5 times,
    and give back the answer that came up most often."""
    todo()
