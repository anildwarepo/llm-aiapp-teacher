# LESSON 23 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_format_source(hit):
    """Exercise 1: hit is {"source": "a.md", "text": "Hello"}. Give back: [a.md] Hello"""
    return f"[{hit['source']}] {hit['text']}"


def ex2_prompt(question, hits):
    """Exercise 2: Give back "Sources:", a new line, all formatted hits with an empty
    line between them, an empty line, and "Question: ..."."""
    sources = "\n\n".join(ex1_format_source(hit) for hit in hits)
    return f"Sources:\n{sources}\n\nQuestion: {question}"


def ex3_answer(question, search, ask):
    """Exercise 3: search(question) gives a list of hits, best first. Each has a "score".
    If there are no hits, or the best score is under 0.2, give back "I don't know."
    without calling ask. Otherwise give back ask(your prompt)."""
    hits = search(question)
    if not hits or hits[0]["score"] < 0.2:
        return "I don't know."
    return ask(ex2_prompt(question, hits))


def ex4_unique_sources(hits):
    """Exercise 4: Give back a list of the sources without doubles, in the same order."""
    names = []
    for hit in hits:
        if hit["source"] not in names:
            names.append(hit["source"])
    return names


def ex5_fake_sources(answer, hits):
    """Exercise 5 (challenge): Models can even make up sources! Give back a list of names
    in [square brackets] in the answer that are not the source of any hit."""
    real = ex4_unique_sources(hits)
    fake = []
    for part in answer.split("[")[1:]:
        name = part.split("]")[0]
        if name not in real:
            fake.append(name)
    return fake
