import json

from aikit import chat
from aikit.config import ROOT
from aikit.index import index, search

RULES = """Use only the sources. If the answer isn't there, say "I don't know."
Keep the answer short. After each fact, write its source in square brackets."""

tests = json.loads((ROOT / "data/eval/rag.json").read_text(encoding="utf-8"))
index()

passed = tokens = 0
for test in tests:
    sources = "\n\n".join(f"[{hit['source']}] {hit['text']}" for hit in search(test["question"]))
    reply = chat([
        {"role": "system", "content": RULES},
        {"role": "user", "content": f"Sources:\n{sources}\n\nQuestion: {test['question']}"},
    ])
    answer = reply.text.replace("\u2019", "'")  # some models write a curly '
    good = test["must_have"].lower() in answer.lower()
    passed += good
    tokens += reply.input_tokens + reply.output_tokens
    print("ok  " if good else "FAIL", test["question"])
    if not good:
        print("       wanted:", test["must_have"])
        print("       got:   ", " ".join(answer.split())[:110])

print(f"\nScore: {passed} of {len(tests)}. Tokens: {tokens}")

# The practice model isn't smart, so don't expect a perfect score. That's the point!
# TRY IT: change count in search, or a sentence in RULES. Does the score change?
