# LESSON 18 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_dot(a, b):
    """Exercise 1: Multiply each pair of numbers and add everything up.
    For [1, 2] and [3, 4] it's 1*3 + 2*4 = 11."""
    return sum(x * y for x, y in zip(a, b))


def ex2_length(a):
    """Exercise 2: The length of a vector: the square root of its dot with itself."""
    return ex1_dot(a, a) ** 0.5


def ex3_similarity(a, b):
    """Exercise 3: Cosine similarity: the dot, divided by both lengths."""
    return ex1_dot(a, b) / (ex2_length(a) * ex2_length(b))


def ex4_closest(target, vectors):
    """Exercise 4: vectors is a dictionary: {name: vector}.
    Give back the name of the vector that is most similar to target."""
    best = None
    for name, vector in vectors.items():
        if best is None or ex3_similarity(target, vector) > ex3_similarity(target, vectors[best]):
            best = name
    return best


def ex5_same_meaning(embed, first, second, limit):
    """Exercise 5 (challenge): embed takes a LIST of texts and gives back a list of
    vectors. True if the similarity of the two texts is at least limit."""
    a, b = embed([first, second])
    return ex3_similarity(a, b) >= limit
