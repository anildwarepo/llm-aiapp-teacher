import json

from aikit import ask, log

ask("Why is the sky blue?")
ask("What is the capital of France?")

print("The last calls:")
log.show(2)

if log.FILE.exists():
    rows = [json.loads(line) for line in log.FILE.read_text(encoding="utf-8").splitlines()]
    print("\nAll calls so far:", len(rows))
    print("All tokens:", sum(row["input_tokens"] + row["output_tokens"] for row in rows))
    print("Slowest call:", max(row["seconds"] for row in rows), "seconds")

# TRY IT: run example 1 of Lesson 29, then use the log to see its steps.
