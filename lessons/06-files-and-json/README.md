# Lesson 6: Files and JSON

**You will learn:** how to read and write files, and the format that AI services use to talk.

## Reading and writing text

```python
from pathlib import Path

file = Path("output/note.txt")
file.parent.mkdir(exist_ok=True)               # make the folder if it's missing
file.write_text("Hello file!", encoding="utf-8")
print(file.read_text(encoding="utf-8"))
```

- `from ... import ...` brings in a tool that somebody already wrote.
- `write_text` replaces everything that was in the file.
- `encoding="utf-8"` makes sure that é, ñ and emoji survive.

## JSON

**JSON** is a way to write lists and dictionaries as text. Almost every web service uses it, including every AI service.

```python
import json

student = {"name": "Ana", "clubs": ["Robotics", "Art"]}
text = json.dumps(student)   # Python -> text
print(text)
back = json.loads(text)      # text -> Python
print(back["clubs"][0])      # Robotics
```

Remember it as **dump** = write out, **load** = read in. The `s` stands for "string". JSON writes `true`, `false` and `null` for `True`, `False` and `None`.

## CSV

A **CSV** file is a simple spreadsheet. The first line has the column names.

```python
import csv

lines = ["name,grade", "Ana,8", "Ben,7"]
for row in csv.DictReader(lines):
    print(row["name"], int(row["grade"]) + 1)
```

Each row is a dictionary. All values are text, so use `int` for numbers.

## Two kinds of data

This course uses a made-up school, Pinewood Falls Middle School. Its data is in the `data` folder:

| Kind | Looks like | Folder | You'll use it for |
|---|---|---|---|
| **Unstructured** | sentences and pages | `data/docs` | RAG (Part 5) |
| **Structured** | rows and columns | `data/tables` | SQL (Part 6) |

## Common mistakes

| You see | Fix |
|---|---|
| `FileNotFoundError` | Your terminal is in a different folder. Look at the path in the error. |
| `JSONDecodeError` | The text isn't correct JSON. It needs `"double quotes"` and no comma at the end. |

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_json.py
uv run python examples/02_school_data.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 6](../../practice/PRACTICE.md#lesson-6).
