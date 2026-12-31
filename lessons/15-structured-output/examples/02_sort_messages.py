# Sorting text into groups is called classification. It's one of the most useful AI jobs.
import json

from aikit import chat

SCHEMA = {
    "type": "object",
    "properties": {"topic": {"type": "string", "enum": ["lunch", "library", "club", "sports", "trip", "other"]}},
    "required": ["topic"],
    "additionalProperties": False,
}

inbox = [
    "Is there a vegetarian lunch?",
    "How long can I keep a library book?",
    "Which club meets on Monday?",
    "My locker is stuck!",
]

counts = {}
for message in inbox:
    reply = chat([{"role": "user", "content": f"Sort this message: {message}"}], schema=SCHEMA)
    topic = json.loads(reply.text)["topic"]
    counts[topic] = counts.get(topic, 0) + 1
    print(f"{topic:<9}{message}")
print(counts)

# TRY IT: add messages that fit two topics. Which one does the model pick?
