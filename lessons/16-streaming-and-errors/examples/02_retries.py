import random
import time


def shaky_server(question):
    """Pretends to be a busy server: it fails about 2 times out of 3."""
    if random.random() < 0.66:
        raise ConnectionError("503: too busy")
    return f"Here is the answer to: {question}"


def ask_with_retries(question, tries=5):
    for attempt in range(tries):
        try:
            return shaky_server(question)
        except ConnectionError as error:
            wait = 0.2 * 2**attempt  # 0.2, 0.4, 0.8, ... (short, so you don't get bored)
            print(f"  try {attempt + 1} failed ({error}), waiting {wait:.1f} s")
            time.sleep(wait)
    return "The AI is busy right now. Please try again in a minute."


for question in ("What is a comet?", "What is a quasar?"):
    print(question)
    print(" ", ask_with_retries(question))

# TRY IT: set tries=2 and run it a few times. When do you see the kind message?
