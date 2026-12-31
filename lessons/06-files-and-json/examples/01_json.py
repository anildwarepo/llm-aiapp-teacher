import json
from pathlib import Path

scores = {"Ana": 12, "Ben": 9}

file = Path("output/scores.json")
file.parent.mkdir(exist_ok=True)
file.write_text(json.dumps(scores, indent=2), encoding="utf-8")
print("Saved this:")
print(file.read_text(encoding="utf-8"))

loaded = json.loads(file.read_text(encoding="utf-8"))
print("Ana has", loaded["Ana"], "points")

# TRY IT: open output/scores.json in your editor. Change a score, then only load it.
