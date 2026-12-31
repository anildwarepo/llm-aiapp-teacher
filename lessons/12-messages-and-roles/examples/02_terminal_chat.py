# A complete chatbot in the terminal. Works best with a real provider.
from aikit import chat

SYSTEM = "You are Pip, a cheerful otter who helps students. Use at most 3 sentences."

messages = [{"role": "system", "content": SYSTEM}]
print("Chat with Pip! Type quit to stop.")
while True:
    text = input("You: ").strip()
    if text.lower() == "quit":
        break
    if not text:
        continue  # nothing typed, so ask again
    messages.append({"role": "user", "content": text})
    reply = chat(messages)
    messages.append(reply.message)
    print("Pip:", reply.text)
    print(f"     ({reply.input_tokens} tokens in, {reply.output_tokens} out)")

# TRY IT: change SYSTEM so that Pip answers like a pirate, or only asks questions.
# Watch the input tokens grow as you chat.
