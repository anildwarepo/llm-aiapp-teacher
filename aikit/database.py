"""Builds the school database from the CSV files, and asks it questions safely.

    uv run python -m aikit.database        build it (safe to run again and again)

Lessons 25 to 27 explain how this works.
"""

import csv
import os
import sqlite3
import time
from pathlib import Path

from .config import ROOT

TABLES = ROOT / "data" / "tables"
FILE = ROOT / "storage" / "school.db"

SCHEMA = """
CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, grade INTEGER);
CREATE TABLE clubs (id INTEGER PRIMARY KEY, name TEXT, day TEXT, room TEXT, teacher TEXT, fee INTEGER);
CREATE TABLE club_members (club_id INTEGER REFERENCES clubs(id), student_id INTEGER REFERENCES students(id));
CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, genre TEXT, pages INTEGER);
CREATE TABLE loans (id INTEGER PRIMARY KEY, book_id INTEGER REFERENCES books(id),
    student_id INTEGER REFERENCES students(id), borrowed_on TEXT, returned_on TEXT);
CREATE TABLE lunch_sales (day TEXT, meal TEXT, sold INTEGER, price REAL);
"""


def build(file=FILE):
    """Make the database from scratch. The result is the same every time."""
    file = Path(file)
    file.parent.mkdir(exist_ok=True)
    draft = file.with_suffix(f".{os.getpid()}.tmp")  # finish it first, then swap it in
    draft.unlink(missing_ok=True)
    db = sqlite3.connect(draft)
    db.executescript(SCHEMA)
    for path in sorted(TABLES.glob("*.csv")):
        with path.open(encoding="utf-8", newline="") as f:
            header, *rows = csv.reader(f)
        rows = [[value or None for value in row] for row in rows]  # empty = NULL
        marks = ", ".join("?" for _ in header)
        db.executemany(f"INSERT INTO {path.stem} ({', '.join(header)}) VALUES ({marks})", rows)
    db.commit()
    db.close()
    os.replace(draft, file)
    return file


def schema_text():
    """The tables, written out so that a model can read them."""
    return SCHEMA.strip()


def run_sql(sql, limit=50, seconds=3):
    """Run ONE read-only query. Gives (column names, rows).

    Three walls protect the data, even if the model writes something bad:
    the file is opened read-only, only reading is allowed, and slow queries stop.
    """
    if not FILE.exists():
        build()
    db = sqlite3.connect(f"{FILE.as_uri()}?mode=ro", uri=True)
    try:
        allowed = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE}
        db.set_authorizer(lambda action, *_: sqlite3.SQLITE_OK if action in allowed else sqlite3.SQLITE_DENY)
        end = time.monotonic() + seconds
        db.set_progress_handler(lambda: time.monotonic() > end, 10_000)
        cursor = db.execute(sql)
        columns = [column[0] for column in cursor.description or []]
        return columns, cursor.fetchmany(limit)
    finally:
        db.close()


if __name__ == "__main__":
    print("Built", build())
    for table in ("students", "clubs", "club_members", "books", "loans", "lunch_sales"):
        print(f"  {table:<13}", run_sql(f"SELECT COUNT(*) FROM {table}")[1][0][0], "rows")
