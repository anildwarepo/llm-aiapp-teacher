# What temperature really does. No AI needed!
import math
import random

# Scores that a model might give to the next word after "My pet is a ..."
scores = {"dog": 3.0, "cat": 2.7, "fish": 1.5, "dragon": 0.2}


def chances(scores, temperature):
    """Turn scores into chances. A low temperature makes the favorite stronger."""
    powers = {word: math.exp(score / temperature) for word, score in scores.items()}
    total = sum(powers.values())
    return {word: power / total for word, power in powers.items()}


for temperature in (0.2, 1.0, 3.0):
    result = chances(scores, temperature)
    print(f"Temperature {temperature}")
    for word, chance in result.items():
        print(f"  {word:<8}{chance:>4.0%} {'#' * round(chance * 30)}")
    picks = random.choices(list(result), weights=list(result.values()), k=8)
    print("  8 tries:", " ".join(picks))

# TRY IT: what happens with temperature 0.01? And with 100?
