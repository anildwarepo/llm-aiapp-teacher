# Hints for Lesson 8

**Exercise 1.** Loop with `for i in range(len(words) - 1)`. If `words[i]` is the target, the next word is `words[i + 1]`.

**Exercise 2.** `words.count(word)` counts one word. Keep the best one so far.

**Exercise 3.** The count divided by how many words there are.

**Exercise 4.** `text.split()` gives the words. Check if the list is empty before you pick the most common one.

**Exercise 5.** Keep a list called `sentence`. The next word depends on `sentence[-1]`. At the end, use `" ".join(sentence)`.
