from aikit.config import ROOT
from aikit.index import split

text = (ROOT / "data/docs/clubs.md").read_text(encoding="utf-8")


def by_length(text, size):
    return [text[i : i + size] for i in range(0, len(text), size)]


def with_overlap(text, size, overlap):
    return [text[i : i + size] for i in range(0, len(text), size - overlap)]


for name, chunks in {
    "By length": by_length(text, 300),
    "With overlap": with_overlap(text, 300, 60),
    "By structure": split(text),
}.items():
    print(f"=== {name}: {len(chunks)} chunks. The third one: ===")
    print(chunks[2].strip())
    print()

# TRY IT: which of the three chunks would help you answer "When is Art Club?"
