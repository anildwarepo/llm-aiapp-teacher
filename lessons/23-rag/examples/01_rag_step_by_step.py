from aikit import ask
from aikit.index import index, search

RULES = """You answer questions about Pinewood Falls Middle School.
Use only the sources. If the answer isn't there, say "I don't know."
After each fact, write its source in square brackets, like [lunch.md]."""


def make_prompt(question, hits):
    sources = "\n\n".join(f"[{hit['source']}] {hit['text']}" for hit in hits)
    return f"Sources:\n{sources}\n\nQuestion: {question}"


index()  # skips everything that didn't change
question = "How much does the Robotics Club fee cost?"

print("1. SEARCH")
hits = search(question, count=2)
for hit in hits:
    print(f"   {hit['score']:.2f}  {hit['text'].splitlines()[0]}")

print("\n2. PROMPT")
prompt = make_prompt(question, hits)
print(prompt)

print("\n3. ANSWER")
print(ask(prompt, system=RULES))

# TRY IT: ask something that isn't in the documents, like "Who is the principal?"
