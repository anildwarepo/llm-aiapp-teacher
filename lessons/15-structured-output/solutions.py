# LESSON 15 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

import json


def ex1_read(text):
    """Exercise 1: Turn JSON text into a dictionary. Give back None if it isn't
    correct JSON. The error is called json.JSONDecodeError."""
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None


def ex2_schema(keys):
    """Exercise 2: Make a schema for a list of keys. All of them are strings, all are
    required, and nothing else is allowed. Look at the README for the shape."""
    return {
        "type": "object",
        "properties": {key: {"type": "string"} for key in keys},
        "required": keys,
        "additionalProperties": False,
    }


def ex3_missing(data, keys):
    """Exercise 3: Give back a list of the keys that are missing from the dictionary."""
    return [key for key in keys if key not in data]


def ex4_cut_out(text):
    """Exercise 4: A model wrote "Sure! {...} Hope that helps!". Give back only
    the part from the first { to the last }."""
    start = text.find("{")
    end = text.rfind("}")
    return text[start : end + 1]


def ex5_ask_for_json(ask, question, keys):
    """Exercise 5 (challenge): Call ask(question). If the answer is correct JSON with
    all the keys, give back the dictionary. If not, try again, up to 3 times in total.
    Then give back None."""
    for _ in range(3):
        data = ex1_read(ask(question))
        if data is not None and not ex3_missing(data, keys):
            return data
    return None
