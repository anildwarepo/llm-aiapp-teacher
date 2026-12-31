# LESSON 34 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_choose(clear_rules, needs_documents, needs_counting):
    """Exercise 1: Give back "code" for clear rules, then "sql" if it needs counting, then "rag"
    if it needs documents, and "prompt" for everything else. Check them in this order."""
    if clear_rules:
        return "code"
    elif needs_counting:
        return "sql"
    elif needs_documents:
        return "rag"
    return "prompt"


def ex2_missing_plan(plan):
    """Exercise 2: plan is a dictionary. Give back a list of the parts that are missing or empty.
    The parts are "who", "input", "output", "data", "test" and "cost"."""
    return [part for part in ["who", "input", "output", "data", "test", "cost"] if not plan.get(part)]


def ex3_cheapest_good(models, minimum):
    """Exercise 3: models is a list of {"name", "score", "price"}. Give back the name of the
    cheapest one with a score of at least minimum, or None."""
    good = [model for model in models if model["score"] >= minimum]
    if not good:
        return None
    return min(good, key=lambda model: model["price"])["name"]


def ex4_route(question, ways, default):
    """Exercise 4: ways is a list of (word, function). Find the first word that's in the question
    (ignore big letters) and give back its function(question). If none fits, use default(question)."""
    for word, way in ways:
        if word in question.lower():
            return way(question)
    return default(question)


def ex5_try_in_order(question, ways, is_good):
    """Exercise 5 (challenge): ways is a list of functions, the cheapest first. Call them one after the
    other until is_good(answer) is True, and give back that answer. If none is good, give back None."""
    for way in ways:
        answer = way(question)
        if is_good(answer):
            return answer
    return None
