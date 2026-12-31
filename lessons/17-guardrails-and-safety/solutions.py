# LESSON 17 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

import re


def ex1_too_long(text, limit):
    """Exercise 1: True if the text has more letters than the limit."""
    return len(text) > limit


def ex2_blocked(text, words):
    """Exercise 2: True if any of the words is in the text. Ignore big and small letters."""
    low = text.lower()
    for word in words:
        if word.lower() in low:
            return True
    return False


def ex3_hide_emails(text):
    """Exercise 3: Replace every email address with [EMAIL].
    The pattern is r"[\\w.+-]+@[\\w-]+\\.\\w+" and you need re.sub."""
    return re.sub(r"[\w.+-]+@[\w-]+\.\w+", "[EMAIL]", text)


def ex4_guard(ask, text, words):
    """Exercise 4: If the text is blocked (exercise 2), give back "I can't help with that."
    without calling ask. Otherwise hide the emails, call ask with the safe text, and
    give back the answer."""
    if ex2_blocked(text, words):
        return "I can't help with that."
    return ask(ex3_hide_emails(text))


def ex5_check_answer(answer, secrets):
    """Exercise 5: If the answer contains any of the secrets, give back
    "[removed]". Otherwise give back the answer."""
    if ex2_blocked(answer, secrets):
        return "[removed]"
    return answer


def ex6_count_strikes(messages, words, limit):
    """Exercise 6 (challenge): messages is a list of texts from one user. Give back
    True if at least limit of them are blocked."""
    strikes = 0
    for message in messages:
        if ex2_blocked(message, words):
            strikes += 1
    return strikes >= limit
