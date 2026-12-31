from aikit import embed

NOTES = ["Physical education is in the gym.", "The cafeteria opens at 11:20.", "Room B-114 is the robotics lab."]


def words(text):
    """The words that say something: long ones, and codes with numbers."""
    return {w for w in text.lower().strip("?.").split() if len(w) > 3}


def keyword_search(question):
    best = max(NOTES, key=lambda note: len(words(question) & words(note)))
    return best if words(question) & words(best) else "(nothing found)"


def vector_search(question):
    target, *vectors = embed([question] + NOTES)
    scores = [sum(x * y for x, y in zip(target, vector)) for vector in vectors]
    return NOTES[scores.index(max(scores))]


for question in ["Where can I eat?", "Where do I do sports?", "What is in B-114?"]:
    print(question)
    print("  keyword:", keyword_search(question))
    print("  vector: ", vector_search(question))

# TRY IT: find a question where keyword search wins.
