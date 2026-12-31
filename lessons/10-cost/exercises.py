# LESSON 10 EXERCISES
#
# Replace each todo() with your own code, save, then run:   uv run pytest
# Check just one:                                            uv run pytest -k ex1
# Stuck? Read HINTS.md before you open solutions.py.

from aikit import todo


def ex1_cost(tokens, price):
    """Exercise 1: The cost of some tokens. The price is for one million tokens."""
    todo()


def ex2_call_cost(input_tokens, output_tokens, input_price, output_price):
    """Exercise 2: The cost of a call: the input part plus the output part."""
    todo()


def ex3_monthly(cost_per_call, users, calls_per_day):
    """Exercise 3: The cost for a month of 30 days."""
    todo()


def ex4_cheapest(prices):
    """Exercise 4: prices is a dictionary: {model name: price}.
    Give back the name of the cheapest model."""
    todo()


def ex5_calls_for_budget(budget, cost_per_call):
    """Exercise 5: How many whole calls can you pay for?"""
    todo()


def ex6_cached_ask(ask, question, saved):
    """Exercise 6 (challenge): saved is a dictionary: {question: answer}.
    If the question is in it, give back that answer without calling ask.
    Otherwise call ask, store the answer in saved, and give it back."""
    todo()
