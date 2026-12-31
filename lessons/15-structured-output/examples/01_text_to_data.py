import json

from aikit import chat

SCHEMA = {
    "type": "object",
    "properties": {
        "day": {"type": "string", "description": "The day of the week"},
        "place": {"type": "string", "description": "Where it happens"},
        "mood": {"type": "string", "enum": ["happy", "sad", "neutral"]},
    },
    "required": ["day", "place", "mood"],
    "additionalProperties": False,
}

notes = [
    "Yay, the art show is on Friday in the gym!",
    "Sadly my bike got broken on Monday in the park.",
]

for note in notes:
    reply = chat([{"role": "user", "content": f"Pull the facts out of this note: {note}"}], schema=SCHEMA)
    data = json.loads(reply.text)
    print(note)
    print("   day:", data["day"], "| place:", data["place"], "| mood:", data["mood"])

# TRY IT: write your own note. Then add a key called "who" to the schema.
