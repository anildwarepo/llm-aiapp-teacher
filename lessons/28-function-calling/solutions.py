# LESSON 28 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

from datetime import date


def ex1_describe(name, description, inputs):
    """Exercise 1: Give back a tool description, like in the README. inputs is a list
    of names. All of them are strings, and all of them are required."""
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {key: {"type": "string"} for key in inputs},
                "required": inputs,
            },
        },
    }


def ex2_run(functions, name, args):
    """Exercise 2: functions is {name: function}, and args is a dictionary. Run the function
    with these args. If the name isn't there, give back "Error: unknown tool"."""
    if name not in functions:
        return "Error: unknown tool"
    return functions[name](**args)


def ex3_result_message(call_id, result):
    """Exercise 3: Give back the message with the role "tool", the tool_call_id, and the
    result as text."""
    return {"role": "tool", "tool_call_id": call_id, "content": str(result)}


def ex4_days_between(first, second):
    """Exercise 4: Write a tool! first and second are dates like "2027-03-12".
    Give back the number of days from the first to the second."""
    return (date.fromisoformat(second) - date.fromisoformat(first)).days


def ex5_ask_with_tools(question, tools, functions, chat):
    """Exercise 5 (challenge): The whole round trip. Call chat(messages, tools=tools). If the
    reply has tool_calls, add reply.message and one result message for each call (each call has
    .id, .name and .args), then call chat again. Give back the final text."""
    messages = [{"role": "user", "content": question}]
    reply = chat(messages, tools=tools)
    if not reply.tool_calls:
        return reply.text
    messages.append(reply.message)
    for call in reply.tool_calls:
        messages.append(ex3_result_message(call.id, ex2_run(functions, call.name, call.args)))
    return chat(messages, tools=tools).text
