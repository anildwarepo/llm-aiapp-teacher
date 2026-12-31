# LESSON 5 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_first_and_last(items):
    """Exercise 1: Give back a list with only the first and the last item."""
    return [items[0], items[-1]]


def ex2_club_of(student):
    """Exercise 2: Give back the value of the key "club", or "none" if it's missing."""
    return student.get("club", "none")


def ex3_user_message(text):
    """Exercise 3: Make a message: a dictionary where role is "user" and
    content is the text."""
    return {"role": "user", "content": text}


def ex4_last_text(messages):
    """Exercise 4: Give back the content of the last message."""
    return messages[-1]["content"]


def ex5_user_texts(messages):
    """Exercise 5: Give back a list with the content of every message
    whose role is "user"."""
    return [m["content"] for m in messages if m["role"] == "user"]


def ex6_count_words(text):
    """Exercise 6 (challenge): Give back a dictionary that says how many times
    each word appears. Use small letters."""
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts
