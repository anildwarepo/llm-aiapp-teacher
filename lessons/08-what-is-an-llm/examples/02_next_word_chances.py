# Real models give every possible next word a chance, then pick one.
followers = ["fish", "fish", "fish", "plants", "pizza"]

counts = {}
for word in followers:
    counts[word] = counts.get(word, 0) + 1

print("The otter eats ...")
for word, count in sorted(counts.items(), key=lambda pair: -pair[1]):
    chance = count / len(followers)
    print(f"  {word:<8}{chance:>5.0%}  {'#' * round(chance * 20)}")

# Your phone's keyboard does the same when it suggests three words.
# TRY IT: change the list so that pizza wins.
