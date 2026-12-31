# LESSON 26 SOLUTIONS
#
# Try the exercises first! Your answer does not have to look like this one.
# If the tests pass, your answer is right.

def ex1_rules(schema):
    """Exercise 1: Give back three lines:
    You write SQLite queries. These are the tables:
    (the schema)
    Answer with one SELECT query and nothing else."""
    return f"You write SQLite queries. These are the tables:\n{schema}\nAnswer with one SELECT query and nothing else."


def ex2_clean(text):
    """Exercise 2: Remove ```sql and ``` from the text, and spaces, new lines
    and a semicolon at the ends."""
    return text.replace("```sql", "").replace("```", "").strip().rstrip(";")


def ex3_answer(question, schema, ask, run):
    """Exercise 3: ask(question, system=rules) gives SQL. Clean it, and give back
    what run(sql) gives you."""
    sql = ex2_clean(ask(question, system=ex1_rules(schema)))
    return run(sql)


def ex4_table(columns, rows):
    """Exercise 4: Make text from a result. The first line has the columns, joined with
    " | ". Then one line for each row in the same way. Values can be numbers!"""
    lines = [" | ".join(columns)]
    for row in rows:
        lines.append(" | ".join(str(value) for value in row))
    return "\n".join(lines)


def ex5_explain_prompt(question, rows):
    """Exercise 5: Give back a prompt with three lines:
    Question: ...
    Result: ...
    Answer the question in one sentence. Use only the result."""
    return f"Question: {question}\nResult: {rows}\nAnswer the question in one sentence. Use only the result."


def ex6_same_result(run, first, second):
    """Exercise 6 (challenge): Do two queries give the same rows? run(sql) gives a list of
    rows. The order doesn't matter. If one of them raises an error, give back False."""
    try:
        return sorted(run(first)) == sorted(run(second))
    except Exception:
        return False
