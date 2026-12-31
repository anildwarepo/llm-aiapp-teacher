from aikit import chat

print("--- Without history ---")
chat([{"role": "user", "content": "My name is Ana."}])
print(chat([{"role": "user", "content": "What is my name?"}]).text)

print("--- With history ---")
messages = [{"role": "user", "content": "My name is Ana."}]
messages.append(chat(messages).message)
messages.append({"role": "user", "content": "What is my name?"})
print(chat(messages).text)

# TRY IT: remove the first message from the list before the last call.
