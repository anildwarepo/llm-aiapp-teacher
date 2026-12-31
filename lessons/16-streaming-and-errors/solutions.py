# LESSON 16 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_join(pieces):
    """Exercise 1: Put all the pieces of a streamed answer together into one text."""
    answer = ""
    for piece in pieces:
        answer += piece
    return answer


def ex2_should_retry(code):
    """Exercise 2: Is it worth trying again? True for 429 and for 500 or more."""
    return code == 429 or code >= 500


def ex3_waits(tries):
    """Exercise 3: Give back a list of waiting times that double: for 4 it's [1, 2, 4, 8]."""
    return [2**attempt for attempt in range(tries)]


def ex4_kind_message(code):
    """Exercise 4: 429 is "Too many questions. Please wait a minute."
    500 or more is "The AI is having a break. Try again soon."
    Anything else is "Something went wrong. Please tell an adult."."""
    if code == 429:
        return "Too many questions. Please wait a minute."
    elif code >= 500:
        return "The AI is having a break. Try again soon."
    return "Something went wrong. Please tell an adult."


def ex5_words(text):
    """Exercise 5: Make your own stream! Use yield to hand out the words one at a time."""
    for word in text.split():
        yield word


def ex6_retry(ask, question, sleep, tries=3):
    """Exercise 6 (challenge): Call ask(question). After a ConnectionError, call
    sleep(1), then sleep(2), then sleep(4)... and try again. After the last try,
    don't sleep. Raise the error instead, so the caller knows about it."""
    for attempt in range(tries):
        try:
            return ask(question)
        except ConnectionError:
            if attempt == tries - 1:
                raise
            sleep(2**attempt)
