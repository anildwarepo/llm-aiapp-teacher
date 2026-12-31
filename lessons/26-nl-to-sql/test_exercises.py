from aikit import ask
from aikit.database import run_sql, schema_text


def rows(sql):
    return run_sql(sql)[1]


def test_ex1(my):
    assert my.ex1_rules("CREATE TABLE cats (name TEXT);") == (
        "You write SQLite queries. These are the tables:\n"
        "CREATE TABLE cats (name TEXT);\n"
        "Answer with one SELECT query and nothing else."
    )


def test_ex2(my):
    assert my.ex2_clean("```sql\nSELECT 1;\n```") == "SELECT 1"
    assert my.ex2_clean("SELECT 1") == "SELECT 1"


def test_ex3(my):
    assert my.ex3_answer("How many students are there?", schema_text(), ask, rows) == [(36,)]


def test_ex4(my):
    assert my.ex4_table(["club", "members"], [("Art", 9), ("Chess", 7)]) == "club | members\nArt | 9\nChess | 7"


def test_ex5(my):
    assert my.ex5_explain_prompt("How many?", [(36,)]) == (
        "Question: How many?\nResult: [(36,)]\nAnswer the question in one sentence. Use only the result."
    )


def test_ex6(my):
    assert my.ex6_same_result(rows, "SELECT id FROM clubs", "SELECT id FROM clubs ORDER BY id DESC") is True
    assert my.ex6_same_result(rows, "SELECT id FROM clubs", "SELECT id FROM books") is False
    assert my.ex6_same_result(rows, "SELECT id FROM clubs", "SELEKT") is False
