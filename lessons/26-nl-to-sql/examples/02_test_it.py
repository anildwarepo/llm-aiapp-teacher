# Evaluation for NL to SQL: we compare the ROWS, not the SQL.
# There are many ways to write the same query, and all of them are fine.
import json

from aikit import ask
from aikit.config import ROOT
from aikit.database import run_sql, schema_text

RULES = f"""You write SQLite queries. These are the tables:
{schema_text()}
returned_on is NULL while a book is still out.
Give back the name AND the number when a question asks for the most, longest or biggest.
Answer with one SELECT query and nothing else."""

tests = json.loads((ROOT / "data/eval/sql.json").read_text(encoding="utf-8"))
passed = 0
for test in tests:
    sql = ask(test["question"], system=RULES).replace("```sql", "").replace("```", "")
    try:
        rows = [list(row) for row in run_sql(sql)[1]]
    except Exception as error:  # any SQL mistake counts as a wrong answer
        rows = str(error)
    good = rows == test["answer"]
    passed += good
    print("ok  " if good else "FAIL", test["question"], "" if good else f"\n       got {rows}")
print(f"Score: {passed} of {len(tests)}")

# TRY IT: delete the line about returned_on. With a real model, does the score change?
