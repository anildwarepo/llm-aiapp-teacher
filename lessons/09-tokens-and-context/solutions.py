# LESSON 9 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_guess_tokens(text):
    """Exercise 1: Guess the tokens: letters divided by 4, rounded, but at least 1."""
    return max(1, round(len(text) / 4))


def ex2_total(messages):
    """Exercise 2: Guess the tokens for all messages together.
    Each message is a dictionary with "content"."""
    total = 0
    for message in messages:
        total += ex1_guess_tokens(message["content"])
    return total


def ex3_fits(messages, window, answer_space):
    """Exercise 3: True if the messages AND answer_space tokens for the answer
    fit into the window."""
    return ex2_total(messages) + answer_space <= window


def ex4_last_messages(messages, count):
    """Exercise 4: Keep the first message (the rules) and the last count messages.
    If there aren't more than that, give back all of them."""
    if len(messages) <= count + 1:
        return messages
    return [messages[0]] + messages[-count:]


def ex5_trim(messages, limit):
    """Exercise 5 (challenge): Give back a new list that is at most limit tokens.
    Keep the first message (the rules) and remove the oldest ones after it.
    Always keep the last message too."""
    kept = list(messages)  # a copy, so the original stays the same
    while ex2_total(kept) > limit and len(kept) > 2:
        kept.pop(1)
    return kept
