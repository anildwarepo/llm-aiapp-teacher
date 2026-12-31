# LESSON 11 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_read_settings(text):
    """Exercise 1: Each line looks like NAME=value. Give back a dictionary.
    Skip empty lines and lines that start with #."""
    settings = {}
    for line in text.splitlines():
        if line and not line.startswith("#"):
            name, value = line.split("=", 1)
            settings[name] = value
    return settings


def ex2_hide_key(key):
    """Exercise 2: Never print a whole key! Show the first 3 letters, then ***"""
    return key[:3] + "***"


def ex3_build_request(model, question):
    """Exercise 3: Give back a dictionary with "model" and "messages".
    messages is a list with one user message."""
    return {"model": model, "messages": [{"role": "user", "content": question}]}


def ex4_read_response(response):
    """Exercise 4: Get the text out of a response. It looks like this:
    {"choices": [{"message": {"role": "assistant", "content": "Hi!"}}]}"""
    return response["choices"][0]["message"]["content"]


def ex5_explain_error(code):
    """Exercise 5: Give back "check your key" for 401, "slow down" for 429,
    "try again later" for 500 or more, and "unknown" for anything else."""
    if code == 401:
        return "check your key"
    elif code == 429:
        return "slow down"
    elif code >= 500:
        return "try again later"
    return "unknown"
