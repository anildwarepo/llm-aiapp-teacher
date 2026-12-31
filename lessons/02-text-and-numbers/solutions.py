# LESSON 2 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_area(width, height):
    """Exercise 1: Give back the area of a rectangle."""
    return width * height


def ex2_clean(text):
    """Exercise 2: Remove the spaces at both ends and make all letters small."""
    return text.strip().lower()


def ex3_mentions_ai(text):
    """Exercise 3: True if the text contains "robot", in big or small letters."""
    return "robot" in text.lower()


def ex4_minutes(seconds):
    """Exercise 4: Turn seconds into text like 2 min 5 s (for 125)."""
    return f"{seconds // 60} min {seconds % 60} s"


def ex5_guess_tokens(text):
    """Exercise 5: Guess the tokens: the number of letters divided by 4,
    rounded to a whole number."""
    return round(len(text) / 4)


def ex6_shorten(text):
    """Exercise 6 (challenge): Give back the first 10 letters followed by ...
    (It's fine if the text is short.)"""
    return text[:10] + "..."
