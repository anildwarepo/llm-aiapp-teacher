# LESSON 12 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_start(rules):
    """Exercise 1: Start a chat: a list with one system message that has the rules."""
    return [{"role": "system", "content": rules}]


def ex2_system_message(job, sentences):
    """Exercise 2: For "a math coach" and 3, give back:
    You are a math coach. Use at most 3 sentences. If you don't know, say so."""
    return f"You are {job}. Use at most {sentences} sentences. If you don't know, say so."


def ex3_turn(messages, question, chat):
    """Exercise 3: One turn of a chat. Add the user's question to messages,
    call chat(messages), add the reply's message, and give back the reply's text."""
    messages.append({"role": "user", "content": question})
    reply = chat(messages)
    messages.append(reply.message)
    return reply.text


def ex4_count_roles(messages):
    """Exercise 4: Count the messages for each role, like {"user": 2, "assistant": 1}."""
    counts = {}
    for message in messages:
        role = message["role"]
        counts[role] = counts.get(role, 0) + 1
    return counts


def ex5_transcript(messages):
    """Exercise 5 (challenge): Make text for a person to read. Leave out the
    system message. Use You: and AI: and put each message on its own line."""
    lines = []
    for message in messages:
        if message["role"] == "user":
            lines.append(f"You: {message['content']}")
        elif message["role"] == "assistant":
            lines.append(f"AI: {message['content']}")
    return "\n".join(lines)
