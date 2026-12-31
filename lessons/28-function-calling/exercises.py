# LESSON 28 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo
from datetime import date


def ex1_describe(name, description, inputs):
    """Exercise 1: Give back a tool description, like in the README. inputs is a list
    of names. All of them are strings, and all of them are required."""
    todo()


def ex2_run(functions, name, args):
    """Exercise 2: functions is {name: function}, and args is a dictionary. Run the function
    with these args. If the name isn't there, give back "Error: unknown tool"."""
    todo()


def ex3_result_message(call_id, result):
    """Exercise 3: Give back the message with the role "tool", the tool_call_id, and the
    result as text."""
    todo()


def ex4_days_between(first, second):
    """Exercise 4: Write a tool! first and second are dates like "2027-03-12".
    Give back the number of days from the first to the second."""
    todo()


def ex5_ask_with_tools(question, tools, functions, chat):
    """Exercise 5 (challenge): The whole round trip. Call chat(messages, tools=tools). If the
    reply has tool_calls, add reply.message and one result message for each call (each call has
    .id, .name and .args), then call chat again. Give back the final text."""
    todo()
