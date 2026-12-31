# A conversation is a list of dictionaries. Each message has a role and content.
messages = []
messages.append({"role": "user", "content": "What is an otter?"})
messages.append({"role": "assistant", "content": "A playful animal that loves water."})
messages.append({"role": "user", "content": "What does it eat?"})

for message in messages:
    who = "You" if message["role"] == "user" else "AI "
    print(f"{who}: {message['content']}")

print("Number of messages:", len(messages))
print("Last question:", messages[-1]["content"])

# TRY IT: print only the messages from the user.
