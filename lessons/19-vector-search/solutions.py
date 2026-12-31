# LESSON 19 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_add(store, text, embed):
    """Exercise 1: Add a dictionary with "text" and "vector" to the store.
    embed takes a LIST and gives back a list of vectors."""
    store.append({"text": text, "vector": embed([text])[0]})


def ex2_score_all(store, target):
    """Exercise 2: Give back a list of (score, text) for every item in the store.
    The score is the dot of target and the item's vector."""
    results = []
    for item in store:
        score = sum(x * y for x, y in zip(target, item["vector"]))
        results.append((score, item["text"]))
    return results


def ex3_top(results, k):
    """Exercise 3: results is a list of (score, text). Give back the k best, best first."""
    return sorted(results, reverse=True)[:k]


def ex4_search(store, question, k, embed):
    """Exercise 4: Put it together! Embed the question, score everything and
    give back the k best."""
    target = embed([question])[0]
    return ex3_top(ex2_score_all(store, target), k)


def ex5_only_good(results, limit):
    """Exercise 5: Give back only the texts whose score is at least limit."""
    return [text for score, text in results if score >= limit]


def ex6_hybrid(vector_results, keyword_results):
    """Exercise 6 (challenge): Both are lists of texts, best first. A text gets
    1 point for first place, 1/2 for second, 1/3 for third... from each list.
    Give back all texts, the most points first."""
    points = {}
    for results in (vector_results, keyword_results):
        for place, text in enumerate(results, start=1):
            points[text] = points.get(text, 0) + 1 / place
    return sorted(points, key=points.get, reverse=True)
