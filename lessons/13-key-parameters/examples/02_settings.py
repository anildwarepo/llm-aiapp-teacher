from aikit import chat

question = [{"role": "user", "content": "Tell me a story about an otter."}]

for limit in (10, 1000):
    reply = chat(question, max_tokens=limit)
    print(f"--- max_tokens={limit}, finish_reason={reply.finish_reason} ---")
    print(reply.text)

print("--- the same question three times, temperature=1 ---")
for _ in range(3):
    print("*", chat(question, max_tokens=1000, temperature=1).text[:100])

# In practice mode the three answers are the same, because it's a pretend model.
# TRY IT: with a real provider, compare temperature=0 and temperature=1.
