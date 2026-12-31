# Uses the real store. The first search builds it if it's empty.
from aikit.index import index, search

print(index())

for question in ["Can I bring my cell phone?", "How long can I keep a book?", "Which club gets muddy?"]:
    print("\n" + question)
    for hit in search(question, count=2):
        print(f"  {hit['score']:.2f}  {hit['source']:<16}{hit['text'].splitlines()[0]}")

# TRY IT: change a sentence in data/docs/lunch.md, run this, and look at the first line.
