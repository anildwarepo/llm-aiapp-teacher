from aikit import chat


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


FUNCTIONS = {"add": add, "multiply": multiply}  # the ONLY functions the model may use


def describe(name, text):
    numbers = {"a": {"type": "integer"}, "b": {"type": "integer"}}
    parameters = {"type": "object", "properties": numbers, "required": ["a", "b"]}
    return {"type": "function", "function": {"name": name, "description": text, "parameters": parameters}}


tools = [describe("add", "Add two numbers."), describe("multiply", "Multiply two numbers.")]

for question in ["What is 48291 x 7734?", "What is 1234 + 8766?"]:
    reply = chat([{"role": "user", "content": question}], tools=tools)
    print(question)
    if not reply.tool_calls:
        print("   no tool used:", reply.text)
    for call in reply.tool_calls:
        print(f"   {call.name}({call.args}) = {FUNCTIONS[call.name](**call.args)}")

# TRY IT: add a tool called subtract. (The practice model doesn't know it, but real ones will.)
