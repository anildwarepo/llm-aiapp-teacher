# The toy model compares words. A real model compares meaning.
import os

from aikit import embed

pairs = [
    ("How do I open my locker?", "My locker is locked"),       # same word, same topic
    ("I feel ill today", "I am sick and need a doctor"),       # no word in common, same meaning
    ("I play the bass", "I caught a bass in the lake"),        # same word, other meaning
]

for kind in ("toy", "local"):
    os.environ["EMBED_PROVIDER"] = kind  # switch models while the program runs
    print(f"--- {kind} ---")
    for a, b in pairs:
        first, second = embed([a, b])
        score = sum(x * y for x, y in zip(first, second))  # these vectors all have length 1
        print(f"  {score:5.2f}  {a}  <->  {b}")

# TRY IT: add a sentence and the same sentence in another language.
