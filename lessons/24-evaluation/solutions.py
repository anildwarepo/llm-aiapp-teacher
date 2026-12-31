# LESSON 24 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_has_fact(answer, fact):
    """Exercise 1: True if the fact is in the answer. Ignore big and small letters."""
    return fact.lower() in answer.lower()


def ex2_score(results):
    """Exercise 2: results is a list of True and False. Give back the percentage of
    True as a whole number. For [True, False, True] it's 67."""
    return round(100 * sum(results) / len(results))


def ex3_hit_rate(tests, search):
    """Exercise 3: Each test has "question" and "source". search(question) gives a list
    of source names. How many tests find the right source, as a percentage?"""
    return ex2_score([test["source"] in search(test["question"]) for test in tests])


def ex4_failures(tests, app):
    """Exercise 4: Each test has "question" and "must_have". app(question) gives an answer.
    Give back a list of the questions whose answer doesn't have the fact."""
    return [test["question"] for test in tests if not ex1_has_fact(app(test["question"]), test["must_have"])]


def ex5_better(tests, old_app, new_app):
    """Exercise 5: Give back "new", "old" or "same": which app fails on fewer tests?"""
    old = len(ex4_failures(tests, old_app))
    new = len(ex4_failures(tests, new_app))
    if new < old:
        return "new"
    elif old < new:
        return "old"
    return "same"


def ex6_broken_by_change(tests, old_app, new_app):
    """Exercise 6 (challenge): The new app may be better overall, but did it break
    something? Give back the questions that the old app got right and the new one gets wrong."""
    old = ex4_failures(tests, old_app)
    return [question for question in ex4_failures(tests, new_app) if question not in old]
