import sqlite3

import pytest

from aikit.database import run_sql


def rows(sql):
    return run_sql(sql)[1]


def test_ex1(my):
    assert my.ex1_looks_safe("  select * from books") is True
    assert my.ex1_looks_safe("WITH x AS (SELECT 1) SELECT * FROM x") is True
    assert my.ex1_looks_safe("DROP TABLE books") is False


def test_ex2(my, tmp_path):
    file = tmp_path / "cats.db"
    with sqlite3.connect(file) as db:
        db.execute("CREATE TABLE cats (name TEXT)")
        db.execute("INSERT INTO cats VALUES ('Tom')")
    safe = my.ex2_open_read_only(file)
    assert safe.execute("SELECT name FROM cats").fetchall() == [("Tom",)]
    with pytest.raises(sqlite3.OperationalError):
        safe.execute("DELETE FROM cats")


def test_ex3(my):
    assert my.ex3_try_sql(rows, "SELECT 1") == ([(1,)], None)
    result, error = my.ex3_try_sql(rows, "SELECT nme FROM students")
    assert result is None
    assert "nme" in error


def test_ex4(my):
    assert my.ex4_fix_prompt("Who?", "SELECT x", "no x") == (
        "Question: Who?\nYour SQL: SELECT x\nError: no x\nWrite a better query."
    )


def test_ex5(my):
    seen = []

    def ask(prompt):
        seen.append(prompt)
        return "SELECT nme FROM students" if len(seen) == 1 else "SELECT COUNT(*) FROM students"

    assert my.ex5_answer("How many?", ask, rows) == [(36,)]
    assert seen[0] == "How many?"
    assert "nme" in seen[1], "Tell the model what went wrong"

    calls = []
    assert my.ex5_answer("Hm?", lambda p: calls.append(p) or "SELEKT", rows, tries=2) is None
    assert len(calls) == 2
