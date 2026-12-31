from aikit import ask
from aikit.index import search

question = "What time does the first bell ring at Pinewood Falls?"

print("Without documents:")
print("  ", ask(question))

hits = search(question)
sources = "\n\n".join(f"[{hit['source']}] {hit['text']}" for hit in hits)
print("With documents:")
print("  ", ask(f"Sources:\n{sources}\n\nQuestion: {question}", system="Answer only from the sources."))

# A real model may invent a time for the first one. The school doesn't even exist!
# TRY IT: tell the model to answer in another language. The sources stay in English.
