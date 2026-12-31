# Lesson 25: SQL Basics

**You will learn:** how to ask a database questions, so that you can check what an AI writes in the next lesson.

## What is a database?

A **database** keeps data in **tables**, like a set of spreadsheets. **SQL** is the language for asking it questions. We use **SQLite**, which is built into Python: the whole database is one file.

Build the school database from the CSV files (you can do this again at any time):

```text
uv run python -m aikit.database
```

| Table | Columns |
|---|---|
| `students` | id, name, grade |
| `clubs` | id, name, day, room, teacher, fee |
| `club_members` | club_id, student_id |
| `books` | id, title, genre, pages |
| `loans` | id, book_id, student_id, borrowed_on, returned_on |
| `lunch_sales` | day, meal, sold, price |

## Asking questions

```sql
SELECT title, pages
FROM books
WHERE pages > 200
ORDER BY pages DESC
LIMIT 3;
```

Read it aloud: give me the title and pages, from the books, where there are more than 200 pages, longest first, and only 3 of them.

- `SELECT *` means all columns.
- Text needs single quotes: `WHERE genre = 'Mystery'`.
- One `=` compares in SQL.
- `DESC` means from high to low.

## Counting and grouping

```sql
SELECT genre, COUNT(*) AS how_many
FROM books
GROUP BY genre;
```

`GROUP BY` makes one row for each genre. You can also use `SUM`, `AVG`, `MIN` and `MAX`. `AS` gives a column a name.

## Joining tables

A loan only stores the *number* of the book. `JOIN` looks up the rest:

```sql
SELECT students.name, books.title
FROM loans
JOIN students ON students.id = loans.student_id
JOIN books ON books.id = loans.book_id;
```

`ON` says which columns belong together.

## Nothing there: NULL

If a book is still out, `returned_on` is empty. That's called `NULL`, and it has its own test: `WHERE returned_on IS NULL`. Writing `= NULL` never works.

## In Python

```python
from aikit.database import run_sql

columns, rows = run_sql("SELECT name, day FROM clubs")
print(columns)
print(rows[0])
```

In the exercises, your function gives back SQL as text. Use `"""triple quotes"""` to write it on several lines.

## Run the examples

In this lesson's folder:

```text
uv run python examples/01_first_queries.py
uv run python examples/02_joins.py
```

## Your turn

Open `exercises.py`, replace each `todo()`, save the file and run `uv run pytest`.

## Build something real

Done with the exercises? Try the [practice prompts for Lesson 25](../../practice/PRACTICE.md#lesson-25).
