# The agent loop, with nothing hidden.
from aikit import chat
from aikit.database import run_sql
from aikit.index import search


def search_docs(query):
    """Search the school's documents."""
    return "\n\n".join(f"[{hit['source']}] {hit['text']}" for hit in search(query, count=2))


def ask_database(sql):
    return str(run_sql(sql)[1])


FUNCTIONS = {"search_docs": search_docs, "run_sql": ask_database}


def describe(name, text, key):
    parameters = {"type": "object", "properties": {key: {"type": "string"}}, "required": [key]}
    return {"type": "function", "function": {"name": name, "description": text, "parameters": parameters}}


tools = [
    describe("search_docs", "Search the school rules and guides. Use it for questions about rules and dates.", "query"),
    describe("run_sql", "Run a SQLite SELECT query. Tables: clubs(id, name, day, room, teacher, fee), "
             "club_members(club_id, student_id), students(id, name, grade).", "sql"),
]
messages = [
    {"role": "system", "content": "You help students. Look things up with your tools. Never guess."},
    {"role": "user", "content": "Which club has the most members, and what are the rules about its fee?"},
]

for step in range(1, 7):
    reply = chat(messages, tools=tools)
    messages.append(reply.message)
    if not reply.tool_calls:
        print("ANSWER:", reply.text)
        break
    for call in reply.tool_calls:
        print(f"Step {step}: {call.name} {call.args}")
        try:
            result = FUNCTIONS[call.name](**call.args)
        except Exception as error:  # tell the model, so it can try again
            result = f"Error: {error}"
        print("   ->", " ".join(result.split())[:120])
        messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
else:
    print("Out of steps!")  # the else of a for loop runs if there was no break

# TRY IT: ask something that needs only one tool. How many steps does it take?
