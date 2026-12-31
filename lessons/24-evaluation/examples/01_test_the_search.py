# Which embedding model finds the right document? Let's measure it!
import json
import os

from aikit import embed_model_name
from aikit.config import ROOT
from aikit.index import index, search

tests = json.loads((ROOT / "data/eval/rag.json").read_text(encoding="utf-8"))
tests = [test for test in tests if test["source"]]  # only those that have an answer

for kind in ("toy", "local"):
    os.environ["EMBED_PROVIDER"] = kind
    index()
    print(f"--- {embed_model_name()} ---")
    for count in (1, 3):
        hits = 0
        for test in tests:
            sources = [hit["source"] for hit in search(test["question"], count)]
            hits += test["source"] in sources  # True counts as 1
        print(f"  right document in the top {count}: {hits} of {len(tests)}")

# TRY IT: add 5 harder questions to data/eval/rag.json, with words that
# the documents don't use. Which model does better now?
