# We use a copy of the documents, so nothing happens to the real ones.
import shutil
import tempfile
from pathlib import Path

from aikit.config import ROOT
from aikit.index import collection, index

work = Path(tempfile.mkdtemp())
docs = work / "docs"
store = work / "store"
shutil.copytree(ROOT / "data/docs", docs)


def run(what):
    print(f"{what:<28}{index(docs, store)}  ->  {collection(store).count()} chunks")


run("First run")
run("Second run, no changes")

lunch = docs / "lunch.md"
lunch.write_text(lunch.read_text(encoding="utf-8").replace("pizza", "pancake"), encoding="utf-8")
run("Edited lunch.md")

(docs / "sports.md").unlink()
run("Deleted sports.md")

(docs / "pool.md").write_text("# Pool\n\n## Rules\n\nNo running.", encoding="utf-8")
run("New file pool.md")
run("No changes again")

# TRY IT: make lunch.md shorter by deleting its last section. What happens to the count?
