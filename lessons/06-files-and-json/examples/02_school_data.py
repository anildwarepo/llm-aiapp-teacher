import csv

from aikit.config import ROOT  # the main folder of the course

# Structured data: rows and columns
with open(ROOT / "data/tables/clubs.csv", encoding="utf-8", newline="") as file:
    clubs = list(csv.DictReader(file))
for club in clubs:
    print(f"{club['name']} meets on {club['day']}")

# Unstructured data: just text
text = (ROOT / "data/docs/library.md").read_text(encoding="utf-8")
print()
print(text[:200], "...")
print("Words in the library guide:", len(text.split()))

# TRY IT: print the clubs that have a fee.
