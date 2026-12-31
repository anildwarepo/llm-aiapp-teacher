# LESSON 27 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

import sqlite3


def ex1_looks_safe(sql):
    """Exercise 1: A first quick check. True if the SQL starts with SELECT or WITH.
    Ignore spaces in front, and big and small letters."""
    first = sql.strip().upper()
    return first.startswith("SELECT") or first.startswith("WITH")


def ex2_open_read_only(path):
    """Exercise 2: The real wall. Give back sqlite3.connect(...) with the address
    file:PATH?mode=ro and uri=True."""
    return sqlite3.connect(f"file:{path}?mode=ro", uri=True)


def ex3_try_sql(run, sql):
    """Exercise 3: Give back (rows, None) if run(sql) works. If it raises an error,
    give back (None, the error as text)."""
    try:
        return run(sql), None
    except Exception as error:
        return None, str(error)


def ex4_fix_prompt(question, sql, error):
    """Exercise 4: Give back four lines:
    Question: ...
    Your SQL: ...
    Error: ...
    Write a better query."""
    return f"Question: {question}\nYour SQL: {sql}\nError: {error}\nWrite a better query."


def ex5_answer(question, ask, run, tries=3):
    """Exercise 5 (challenge): Call ask(question) to get SQL, and run it. If it fails, call
    ask with the prompt from exercise 4, and run that. Stop after tries queries.
    Give back the rows, or None if nothing worked."""
    prompt = question
    for _ in range(tries):
        sql = ask(prompt)
        rows, error = ex3_try_sql(run, sql)
        if error is None:
            return rows
        prompt = ex4_fix_prompt(question, sql, error)
    return None
