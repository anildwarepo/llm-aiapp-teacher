# The same idea with the finished loop from aikit/agent.py
from aikit.agent import Tool, run_agent


def text_input(name):
    return {"type": "object", "properties": {name: {"type": "string"}}, "required": [name]}


weather = {"Oslo": "3 degrees, snow", "Lima": "22 degrees, cloudy"}
notes = []


def save_note(note):
    notes.append(note)
    return "Saved."


tools = [
    Tool("get_weather", "The weather right now in a city.", text_input("city"), lambda city: weather.get(city, "unknown")),
    Tool("save_note", "Save a note for the user.", text_input("note"), save_note),
]

messages = [{"role": "user", "content": "What is the weather in Oslo? And remember to pack boots."}]
reply = run_agent(messages, tools, on_step=lambda call, result: print("  used", call.name, call.args, "->", result))
print(reply.text)
print("Notes:", notes)
print("Messages in the conversation now:", len(messages))

# TRY IT: add a tool of your own. What does the model need to know about it?
