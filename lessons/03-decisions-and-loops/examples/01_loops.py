scores = [70, 95, 82, 58]

best = 0
for score in scores:
    if score > best:
        best = score
    if score >= 90:
        print(score, "- wow!")
    elif score >= 60:
        print(score, "- passed")
    else:
        print(score, "- try again")

print("Best score:", best)

# TRY IT: also find the lowest score. What number should you start with?
