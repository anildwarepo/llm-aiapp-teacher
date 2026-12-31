# LESSON 6 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

import csv
import json
from pathlib import Path


def ex1_to_json(data):
    """Exercise 1: Turn a dictionary into JSON text."""
    return json.dumps(data)


def ex2_name_from_json(text):
    """Exercise 2: The text is JSON with a key "name". Give back the name."""
    return json.loads(text)["name"]


def ex3_save(path, text):
    """Exercise 3: Write the text to the file, then read it again
    and give back what you read."""
    file = Path(path)
    file.write_text(text, encoding="utf-8")
    return file.read_text(encoding="utf-8")


def ex4_word_count(path):
    """Exercise 4: How many words are in the file?"""
    return len(Path(path).read_text(encoding="utf-8").split())


def ex5_total(lines):
    """Exercise 5: lines is CSV with the columns item and price.
    Add up the prices. They are whole numbers."""
    total = 0
    for row in csv.DictReader(lines):
        total = total + int(row["price"])
    return total


def ex6_add_message(path, role, content):
    """Exercise 6 (challenge): The file holds a JSON list of messages, or
    doesn't exist yet. Add a message, save the file, and give back the list."""
    file = Path(path)
    messages = []
    if file.exists():
        messages = json.loads(file.read_text(encoding="utf-8"))
    messages.append({"role": role, "content": content})
    file.write_text(json.dumps(messages), encoding="utf-8")
    return messages
