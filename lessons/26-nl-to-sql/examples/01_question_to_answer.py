from aikit import ask
from aikit.database import run_sql, schema_text

RULES = f"""You write SQLite queries for a school database. These are the tables:
{schema_text()}

Notes:
- returned_on is NULL while a book is still out.
- Dates are text, like 2026-11-20.
Answer with one SELECT query and nothing else. No explanation, no backticks."""


def clean(text):
    return text.replace("```sql", "").replace("```", "").strip()


for question in [
    "Which club has the most members?",
    "How many books are not returned yet?",
    "What is the most popular book?",
]:
    sql = clean(ask(question, system=RULES))
    columns, rows = run_sql(sql)
    print(question)
    print("  SQL:   ", " ".join(sql.split()))
    print("  Answer:", rows)

# TRY IT: with a real model, ask your own question. Then check the SQL. Is it right?
