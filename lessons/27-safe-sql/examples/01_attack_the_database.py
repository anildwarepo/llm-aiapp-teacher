from aikit.database import run_sql

attacks = [
    "DROP TABLE students",
    "DELETE FROM books WHERE id = 1",
    "UPDATE clubs SET fee = 1000",
    "SELECT 1; DROP TABLE students",
    "ATTACH DATABASE 'other.db' AS other",
    "WITH RECURSIVE forever(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM forever) SELECT COUNT(*) FROM forever",
]

for sql in attacks:
    try:
        run_sql(sql, seconds=1)
        print("IT WORKED (bad!):", sql)
    except Exception as error:  # every kind of error means the wall held
        print(f"blocked: {sql[:45]:<46}{error}")

print("\nStudents still there:", run_sql("SELECT COUNT(*) FROM students")[1][0][0])

# TRY IT: can you write a query that breaks something? That's how testers think.
