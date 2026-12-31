# LESSON 4 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_triple(number):
    """Exercise 1: Give back three times the number."""
    return number * 3


def ex2_introduce(name, role="student"):
    """Exercise 2: For "Ana" give back: Ana is a student
    For "Ana" with role="coder" give back: Ana is a coder"""
    return f"{name} is a {role}"


def ex3_biggest(a, b):
    """Exercise 3: Give back the bigger number. Use if, not max."""
    if a > b:
        return a
    return b


def ex4_make_prompt(question, words=50):
    """Exercise 4: For "Why?" give back: Answer in at most 50 words: Why?"""
    return f"Answer in at most {words} words: {question}"


def ex5_ask_politely(ask, question):
    """Exercise 5: ask is a function! Add "Please: " in front of the question,
    give that to ask, and give back what it answers."""
    return ask(f"Please: {question}")


def ex6_try_all(ask, questions):
    """Exercise 6 (challenge): Call ask for every question.
    Give back a list with all the answers."""
    answers = []
    for question in questions:
        answers.append(ask(question))
    return answers
