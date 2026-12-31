# LESSON 29 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_is_done(reply):
    """Exercise 1: The agent is done when the reply has no tool_calls. True or False?"""
    todo()


def ex2_safe_run(function, args):
    """Exercise 2: Run function(**args) and give back the result as text. If it raises
    an error, give back "Error: " and the error's message."""
    todo()


def ex3_one_step(messages, functions, chat):
    """Exercise 3: One round. Call chat(messages) and append reply.message. For each call in
    reply.tool_calls, run functions[call.name] safely and append a tool message with
    the call's id. Give back the reply."""
    todo()


def ex4_agent(goal, functions, chat, max_steps=5):
    """Exercise 4: Build the agent! Start with one user message that has the goal. Do steps
    until it's done, then give back the text. After max_steps, give back "Out of steps"."""
    todo()


def ex5_repeats(history):
    """Exercise 5 (challenge): Is the agent stuck? history is a list of (tool name, args).
    True if the last three are all the same."""
    todo()
