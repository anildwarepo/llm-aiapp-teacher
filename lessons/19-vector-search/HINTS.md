# Hints for Lesson 19

**Exercise 1.** `embed([text])` gives a list with one vector. Take it with `[0]`.

**Exercise 2.** For each item, multiply the pairs and add them up, like in Lesson 18. Append `(score, item["text"])`.

**Exercise 3.** `sorted(results, reverse=True)` compares the scores first, because they come first in each pair.

**Exercise 4.** Three steps, and two of them are your earlier answers.

**Exercise 5.** A list comprehension with an `if`.

**Exercise 6.** `enumerate(results, start=1)` gives (1, first), (2, second)... Collect points in a dictionary, like counting.
