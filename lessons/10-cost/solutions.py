# LESSON 10 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_cost(tokens, price):
    """Exercise 1: The cost of some tokens. The price is for one million tokens."""
    return tokens * price / 1_000_000


def ex2_call_cost(input_tokens, output_tokens, input_price, output_price):
    """Exercise 2: The cost of a call: the input part plus the output part."""
    return ex1_cost(input_tokens, input_price) + ex1_cost(output_tokens, output_price)


def ex3_monthly(cost_per_call, users, calls_per_day):
    """Exercise 3: The cost for a month of 30 days."""
    return cost_per_call * users * calls_per_day * 30


def ex4_cheapest(prices):
    """Exercise 4: prices is a dictionary: {model name: price}.
    Give back the name of the cheapest model."""
    best = None
    for name, price in prices.items():
        if best is None or price < prices[best]:
            best = name
    return best


def ex5_calls_for_budget(budget, cost_per_call):
    """Exercise 5: How many whole calls can you pay for?"""
    return int(budget / cost_per_call)


def ex6_cached_ask(ask, question, saved):
    """Exercise 6 (challenge): saved is a dictionary: {question: answer}.
    If the question is in it, give back that answer without calling ask.
    Otherwise call ask, store the answer in saved, and give it back."""
    if question not in saved:
        saved[question] = ask(question)
    return saved[question]
