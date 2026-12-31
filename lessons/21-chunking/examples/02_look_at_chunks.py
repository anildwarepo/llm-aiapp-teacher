# Always look at your chunks! It's the best way to find problems.
from aikit.config import ROOT
from aikit.index import split

total = 0
for path in sorted((ROOT / "data/docs").glob("*.md")):
    chunks = split(path.read_text(encoding="utf-8"))
    total += len(chunks)
    print(f"{path.name}: {len(chunks)} chunks")
    for chunk in chunks:
        print(f"   {len(chunk):>4} letters  {chunk.splitlines()[0]}")
print("All together:", total)

# TRY IT: write your own .md file in data/docs with some ## headings and run this again.
# (Delete it afterwards, or keep it and see what happens in Lesson 22!)
