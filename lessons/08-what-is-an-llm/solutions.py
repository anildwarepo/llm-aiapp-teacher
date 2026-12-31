# LESSON 8 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_followers(words, target):
    """Exercise 1: Give back a list of every word that comes right after target.
    For ["a", "b", "a", "c"] and "a", that is ["b", "c"]."""
    found = []
    for i in range(len(words) - 1):
        if words[i] == target:
            found.append(words[i + 1])
    return found


def ex2_most_common(words):
    """Exercise 2: Give back the word that appears most often."""
    best = words[0]
    for word in words:
        if words.count(word) > words.count(best):
            best = word
    return best


def ex3_chance(words, target):
    """Exercise 3: Which part of the words is target? For 1 out of 4, give back 0.25."""
    return words.count(target) / len(words)


def ex4_predict(text, word):
    """Exercise 4: Split the text into words, find what follows the word, and
    give back the most common one. Give back None if nothing follows it.
    You can use your answers to exercises 1 and 2."""
    found = ex1_followers(text.split(), word)
    if not found:
        return None
    return ex2_most_common(found)


def ex5_write(text, start, count):
    """Exercise 5 (challenge): Begin with the word start and add count more words.
    Always use the most common next word. Stop early if there is none.
    Give back the sentence as text."""
    sentence = [start]
    for _ in range(count):
        following = ex4_predict(text, sentence[-1])
        if following is None:
            break
        sentence.append(following)
    return " ".join(sentence)
