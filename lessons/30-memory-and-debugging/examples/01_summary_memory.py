from aikit import ask


def shrink(messages, keep=2):
    """Replace old messages with a summary. The newest ones stay as they are."""
    rules, old, new = messages[0], messages[1:-keep], messages[-keep:]
    if not old:
        return messages
    text = "\n".join(f"{m['role']}: {m['content']}" for m in old)
    summary = ask(f"Summarize this chat in 2 sentences. Keep names and facts.\n{text}", max_tokens=1000)
    return [rules, {"role": "user", "content": f"Summary of our chat so far: {summary}"}] + new


messages = [{"role": "system", "content": "You are a study coach."}]
for i in range(1, 6):
    messages.append({"role": "user", "content": f"Question number {i} about fractions, with quite a lot of words in it."})
    messages.append({"role": "assistant", "content": f"Answer number {i}, which is also rather long and explains a lot."})

small = shrink(messages)
print("Messages:", len(messages), "->", len(small))
print("Letters: ", sum(len(m["content"]) for m in messages), "->", sum(len(m["content"]) for m in small))
for message in small:
    print(f"  {message['role']:<10}{message['content'][:90]}")

# TRY IT: keep=4. In practice mode the summary is only pretend. Try a real model!
