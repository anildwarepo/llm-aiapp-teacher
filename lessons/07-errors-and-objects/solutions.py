# LESSON 7 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

from dataclasses import dataclass


@dataclass
class Reply:
    """What an AI sent back. You don't need to change this class."""

    text: str
    input_tokens: int = 0
    output_tokens: int = 0


def ex1_safe_divide(a, b):
    """Exercise 1: Give back a divided by b. If b is 0, give back None. Use try."""
    try:
        return a / b
    except ZeroDivisionError:
        return None


def ex2_check_key(key):
    """Exercise 2: If the key is empty, raise a ValueError. Otherwise give back the key."""
    if key == "":
        raise ValueError("The key is empty")
    return key


def ex3_total_tokens(reply):
    """Exercise 3: Add the reply's input_tokens and output_tokens."""
    return reply.input_tokens + reply.output_tokens


def ex4_make_reply(text):
    """Exercise 4: Make a Reply with this text and 5 output tokens."""
    return Reply(text, output_tokens=5)


def ex5_ask_safely(ask, question):
    """Exercise 5: Call ask(question) and give back the answer.
    If it raises a ConnectionError, give back "Sorry, try again later."."""
    try:
        return ask(question)
    except ConnectionError:
        return "Sorry, try again later."


def ex6_try_three_times(ask, question):
    """Exercise 6 (challenge): Call ask(question). If it raises a
    ConnectionError, try again, up to 3 times in total. Then give back None."""
    for _ in range(3):
        try:
            return ask(question)
        except ConnectionError:
            pass  # do nothing, so the loop goes around again
    return None
