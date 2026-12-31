# LESSON 30 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

import json
from pathlib import Path


def ex1_split(messages, keep):
    """Exercise 1: Give back three things: the first message, the old messages in between,
    and the last keep messages."""
    return messages[0], messages[1:-keep], messages[-keep:]


def ex2_shrink(messages, keep, summarize):
    """Exercise 2: If there are no old messages, give back messages. Otherwise give back: the first
    message, a user message with "Summary: " and summarize(old), then the last ones."""
    first, old, new = ex1_split(messages, keep)
    if not old:
        return messages
    return [first, {"role": "user", "content": f"Summary: {summarize(old)}"}] + new


def ex3_save_note(path, note):
    """Exercise 3: Add the note to the end of the file, on a line of its own.
    Open the file with "a" to append."""
    with open(path, "a", encoding="utf-8") as file:
        file.write(note + "\n")


def ex4_read_notes(path):
    """Exercise 4: Give back a list of all notes, or [] if the file doesn't exist."""
    file = Path(path)
    if not file.exists():
        return []
    return file.read_text(encoding="utf-8").splitlines()


def ex5_total_tokens(lines):
    """Exercise 5: Each line is JSON with "input_tokens" and "output_tokens".
    Add up all of them."""
    total = 0
    for line in lines:
        row = json.loads(line)
        total += row["input_tokens"] + row["output_tokens"]
    return total


def ex6_tool_counts(lines):
    """Exercise 6 (challenge): Each line is JSON with "tools_asked_for", a list like
    [{"name": "search", "args": {}}]. Count how often each tool was used."""
    counts = {}
    for line in lines:
        for tool in json.loads(line)["tools_asked_for"]:
            counts[tool["name"]] = counts.get(tool["name"], 0) + 1
    return counts
