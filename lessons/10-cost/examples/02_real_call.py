from aikit import chat

reply = chat([{"role": "user", "content": "Why is the sky blue? One sentence."}])

print(reply.text)
print("Model: ", reply.model)
print("Input: ", reply.input_tokens, "tokens")
print("Output:", reply.output_tokens, "tokens")
if reply.cost is None:
    print("Cost:   I don't know this model's price. Add it to aikit/cost.py.")
else:
    print(f"Cost:   ${reply.cost:.6f}")

# This uses practice mode until you set up a provider in Lesson 11.
# TRY IT: ask for a long story instead. Which number grows?
