# LESSON 13 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_settings_for(job):
    """Exercise 1: Give back the settings as a dictionary with "temperature":
    0 for "facts", 0.9 for "story", and 0.5 for anything else."""
    if job == "facts":
        return {"temperature": 0}
    elif job == "story":
        return {"temperature": 0.9}
    return {"temperature": 0.5}


def ex2_was_cut(finish_reason):
    """Exercise 2: True if the answer was cut off."""
    return finish_reason == "length"


def ex3_most_likely(chances):
    """Exercise 3: Temperature 0 always takes the favorite. chances is like
    {"dog": 0.6, "cat": 0.4}. Give back the word with the highest chance."""
    best = None
    for word, chance in chances.items():
        if best is None or chance > chances[best]:
            best = word
    return best


def ex4_apply_stop(text, stop):
    """Exercise 4: Give back only the text before the stop text.
    If the stop text isn't there, give back everything."""
    return text.split(stop)[0]


def ex5_top_p(chances, p):
    """Exercise 5 (challenge): Go through the words from the highest chance to
    the lowest. Collect words until their chances add up to at least p.
    Give back the list of words."""
    kept = []
    total = 0
    for word in sorted(chances, key=chances.get, reverse=True):
        kept.append(word)
        total += chances[word]
        if total >= p:
            break
    return kept
