# Lesson 26: NL to SQL

**You will learn:** how to let people ask a database questions in plain English.

## The idea

**NL** means **natural language**: the way people talk. The model translates it into SQL, your program runs that, and the user gets the answer:

```text
"Which club is the biggest?" -> model -> SELECT ... -> database -> "Robotics Club, with 14 members"
```

The model doesn't count anything itself. The **database** does the math, so the numbers are right, if the SQL is right.

## Tell the model about your tables

It can't see your database. So put the **schema**, the list of tables and columns, into the system message:

```python
from aikit import ask
from aikit.database import run_sql, schema_text

RULES = f"""You write SQLite queries. These are the tables:
{schema_text()}
Answer with one SELECT query and nothing else."""

sql = ask("What is the longest book?", system=RULES)
print(sql)
print(run_sql(sql))
```

Things that help a lot:

- **Explain what isn't obvious:** "returned_on is NULL while the book is still out."
- **Show values:** "genre is one of: Fantasy, Mystery, Science..."
- **Give examples** of questions and their SQL. That's few-shot prompting from Lesson 14.
- **Give it a way out:** "If the tables can't answer it, write: SELECT 'unknown'."

## Clean the answer

Models love to wrap code in a block with three backticks. Remove it before you run the SQL. You'll write that in exercise 2.

## From rows to a sentence

`[('Robotics Club', 14)]` isn't nice to read. Send the question and the rows to the model again, and ask for one sentence. Show the SQL as well, so people who know SQL can check it.

## The sneaky mistakes

Broken SQL gives an error, so you notice. Worse is SQL that runs but answers a **different question**. "How many books were borrowed?" Do you mean loans, or different books? So test with questions you know the answers to, like in Lesson 24.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_question_to_answer.py
uv run python examples/02_test_it.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 26](../../practice/PRACTICE.md#lesson-26).
