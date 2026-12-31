import json
from pathlib import Path

from aikit import embed, embed_model_name

RULES = [
    "Phones stay in your locker, switched off, all day.",
    "Pizza is served on Fridays.",
    "You can borrow up to 4 books at a time.",
    "Hats are not allowed in class.",
    "If you are sick, a parent must call the office before 9:00.",
]

# Step 1: embed everything once and save it, so the next search is quick
file = Path(f"output/vectors-{embed_model_name()}.json")
file.parent.mkdir(exist_ok=True)
store = [{"text": text, "vector": vector} for text, vector in zip(RULES, embed(RULES))]
file.write_text(json.dumps(store), encoding="utf-8")
print(f"Saved {len(store)} vectors, {file.stat().st_size // 1024} KB")


def search(question, k=2):
    target = embed([question])[0]
    scored = [(sum(x * y for x, y in zip(target, item["vector"])), item["text"]) for item in store]
    return sorted(scored, reverse=True)[:k]


for question in ["Can I use my mobile?", "I have a fever", "When do we get pizza?"]:
    print("\n" + question)
    for score, text in search(question):
        print(f"  {score:.2f}  {text}")

# TRY IT: ask something the rules don't cover. What score do you get?
