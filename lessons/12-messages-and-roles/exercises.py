# LESSON 12 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_start(rules):
    """Exercise 1: Start a chat: a list with one system message that has the rules."""
    todo()


def ex2_system_message(job, sentences):
    """Exercise 2: For "a math coach" and 3, give back:
    You are a math coach. Use at most 3 sentences. If you don't know, say so."""
    todo()


def ex3_turn(messages, question, chat):
    """Exercise 3: One turn of a chat. Add the user's question to messages,
    call chat(messages), add the reply's message, and give back the reply's text."""
    todo()


def ex4_count_roles(messages):
    """Exercise 4: Count the messages for each role, like {"user": 2, "assistant": 1}."""
    todo()


def ex5_transcript(messages):
    """Exercise 5 (challenge): Make text for a person to read. Leave out the
    system message. Use You: and AI: and put each message on its own line."""
    todo()
