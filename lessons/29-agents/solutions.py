# LESSON 29 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_is_done(reply):
    """Exercise 1: The agent is done when the reply has no tool_calls. True or False?"""
    return not reply.tool_calls


def ex2_safe_run(function, args):
    """Exercise 2: Run function(**args) and give back the result as text. If it raises
    an error, give back "Error: " and the error's message."""
    try:
        return str(function(**args))
    except Exception as error:
        return f"Error: {error}"


def ex3_one_step(messages, functions, chat):
    """Exercise 3: One round. Call chat(messages) and append reply.message. For each call in
    reply.tool_calls, run functions[call.name] safely and append a tool message with
    the call's id. Give back the reply."""
    reply = chat(messages)
    messages.append(reply.message)
    for call in reply.tool_calls:
        result = ex2_safe_run(functions[call.name], call.args)
        messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    return reply


def ex4_agent(goal, functions, chat, max_steps=5):
    """Exercise 4: Build the agent! Start with one user message that has the goal. Do steps
    until it's done, then give back the text. After max_steps, give back "Out of steps"."""
    messages = [{"role": "user", "content": goal}]
    for _ in range(max_steps):
        reply = ex3_one_step(messages, functions, chat)
        if ex1_is_done(reply):
            return reply.text
    return "Out of steps"


def ex5_repeats(history):
    """Exercise 5 (challenge): Is the agent stuck? history is a list of (tool name, args).
    True if the last three are all the same."""
    return len(history) >= 3 and history[-1] == history[-2] == history[-3]
