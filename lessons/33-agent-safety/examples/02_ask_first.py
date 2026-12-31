# This one asks YOU. Type yes or no.
from aikit.agent import Tool, run_agent

notes = []


def save_note(note):
    notes.append(note)
    return "Saved."


def approve(call):
    answer = input(f"The agent wants to save: {call.args}. Is that OK? (yes/no) ")
    return answer.strip().lower() in ("y", "yes")


inputs = {"type": "object", "properties": {"note": {"type": "string"}}, "required": ["note"]}
tools = [Tool("save_note", "Save a note for the user.", inputs, save_note, needs_ok=True)]

messages = [{"role": "user", "content": "Please remember: my science project is due on March 12."}]
print(run_agent(messages, tools, approve=approve).text)
print("Notes:", notes)

# TRY IT: run it twice, once with yes and once with no.
