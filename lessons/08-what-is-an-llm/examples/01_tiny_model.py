# A language model in 20 lines. It learns which word follows which.
import random

TRAINING_TEXT = """
the otter swims in the river . the otter eats fish . the cat eats fish .
the cat sleeps on the sofa . the dog swims in the lake . the dog sleeps on the rug .
"""

words = TRAINING_TEXT.split()
followers = {}
for now, after in zip(words, words[1:]):  # look at each pair of neighbors
    followers.setdefault(now, []).append(after)

print("After 'the' it has seen:", followers["the"])
print("After 'eats' it has seen:", followers["eats"])
print()

for _ in range(5):
    sentence = ["the"]
    while sentence[-1] != "." and len(sentence) < 12:
        sentence.append(random.choice(followers[sentence[-1]]))
    print(" ".join(sentence))

# Look closely! Some of these sentences were never in the training text.
# "the cat swims in the lake" sounds fine, but nobody said it. A hallucination!
# TRY IT: add your own sentences. The more text, the better the guesses.
